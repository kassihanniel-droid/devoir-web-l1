import asyncio
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

import edge_tts
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
BUILD = Path(os.environ.get("PHOENIX_BUILD", "/tmp/phoenix-film/build"))
SCENES = json.loads((ROOT / "scenes.json").read_text(encoding="utf-8"))
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 1280, 720, 24
VOICE = "fr-FR-DeniseNeural"
RATE = "-4%"
FONT_PATH = ROOT / "assets" / "Inter.ttf"

BG = (7, 15, 28)
WHITE = (239, 244, 255)
MUTED = (154, 171, 196)
ORANGE = (255, 180, 84)
TEAL = (79, 209, 197)
PURPLE = (167, 139, 250)
GREEN = (110, 231, 183)
RED = (251, 113, 133)
BLUE = (96, 165, 250)
FONT_CACHE = {}


def font(size, bold=False):
    key = (size, bold)
    if key not in FONT_CACHE:
        value = ImageFont.truetype(str(FONT_PATH), size)
        if bold:
            value.set_variation_by_name("Bold")
        FONT_CACHE[key] = value
    return FONT_CACHE[key]


def rgba(color, alpha=255):
    return tuple(color) + (int(max(0, min(255, alpha))),)


def clamp(value, low=0.0, high=1.0):
    return max(low, min(high, value))


def ease(value):
    value = clamp(value)
    return value * value * (3 - 2 * value)


def text(draw, xy, value, size=20, fill=WHITE, bold=False, anchor="la", alpha=255):
    draw.text(xy, value, font=font(size, bold), fill=rgba(fill, alpha), anchor=anchor)


def wrap(draw, value, max_width, size=18, bold=False):
    words = value.split()
    lines = []
    current = ""
    for word in words:
        candidate = (current + " " + word).strip()
        if draw.textlength(candidate, font=font(size, bold)) <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def paragraph(draw, xy, value, max_width, size=18, fill=MUTED, line_gap=8, alpha=255):
    x, y = xy
    for line in wrap(draw, value, max_width, size):
        text(draw, (x, y), line, size, fill, alpha=alpha)
        y += size + line_gap
    return y


def make_background():
    y = np.linspace(0, 1, H)[:, None, None]
    top = np.array([7, 15, 28])[None, None, :]
    bottom = np.array([15, 31, 52])[None, None, :]
    array = np.repeat(top * (1 - y) + bottom * y, W, axis=1)
    xx = np.linspace(-1, 1, W)[None, :, None]
    yy = np.linspace(-1, 1, H)[:, None, None]
    glow = np.exp(-((xx - 0.45) ** 2 + (yy + 0.25) ** 2) * 3.2)
    array = np.clip(array + glow * np.array([8, 15, 24]), 0, 255).astype(np.uint8)
    image = Image.fromarray(array, "RGB")
    draw = ImageDraw.Draw(image, "RGBA")
    for x in range(0, W, 80):
        draw.line((x, 0, x, H), fill=(130, 160, 200, 8), width=1)
    for y_value in range(0, H, 80):
        draw.line((0, y_value, W, y_value), fill=(130, 160, 200, 8), width=1)
    return image


BACKGROUND = make_background()
BLACK = Image.new("RGB", (W, H), (0, 0, 0))

POS = {
    "Yopougon": (70, 370),
    "Attécoubé": (190, 370),
    "Adjamé": (320, 370),
    "Abobo": (320, 220),
    "Cocody": (450, 370),
    "Plateau": (580, 370),
    "Treichville": (730, 370),
    "Marcory": (580, 530),
    "Koumassi": (730, 530),
    "Port-Bouët": (880, 530),
}

EDGES = [
    ("Yopougon", "Attécoubé"),
    ("Attécoubé", "Adjamé"),
    ("Adjamé", "Abobo"),
    ("Adjamé", "Cocody"),
    ("Adjamé", "Plateau"),
    ("Cocody", "Plateau"),
    ("Cocody", "Marcory"),
    ("Plateau", "Treichville"),
    ("Marcory", "Treichville"),
    ("Marcory", "Koumassi"),
    ("Koumassi", "Port-Bouët"),
]

BFS_PATH = ["Yopougon", "Attécoubé", "Adjamé", "Plateau", "Treichville"]
DFS_PATH = ["Yopougon", "Attécoubé", "Adjamé", "Cocody", "Marcory", "Treichville"]


def edge_key(a, b):
    return tuple(sorted((a, b)))


def path_edges(path):
    return {edge_key(a, b) for a, b in zip(path, path[1:])}


def draw_graph(image, states=None, path=None, current=None, dead=None, alpha=255, labels=True):
    states = states or {}
    path = path or []
    dead = dead or set()
    draw = ImageDraw.Draw(image, "RGBA")
    highlighted = path_edges(path)
    for a, b in EDGES:
        key = edge_key(a, b)
        color = ORANGE if key in highlighted else (100, 120, 150)
        width = 5 if key in highlighted else 2
        draw.line((*POS[a], *POS[b]), fill=rgba(color, alpha * (0.95 if key in highlighted else 0.42)), width=width)
    for name, (x, y) in POS.items():
        color = states.get(name, (148, 163, 184))
        if name in dead:
            color = RED
        if name == current:
            color = ORANGE
            radius = 25 + 4 * math.sin(current.__len__() + x * 0.01)
            draw.ellipse((x - radius - 8, y - radius - 8, x + radius + 8, y + radius + 8), outline=rgba(ORANGE, alpha * 0.25), width=3)
        else:
            radius = 18
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=rgba((15, 29, 48), alpha), outline=rgba(color, alpha), width=4 if name == current else 3)
        if name in dead:
            text(draw, (x, y), "×", 22, RED, True, "mm", alpha)
        elif labels:
            offset = -30 if name == "Abobo" else 30
            anchor = "mm" if offset > 0 else "mm"
            text(draw, (x, y + offset), name, 14, color, name == current, anchor, alpha)


def base_scene(scene, index, custom=False):
    image = BACKGROUND.copy()
    draw = ImageDraw.Draw(image, "RGBA")
    text(draw, (48, 30), "PHOENIX  /  INITIATION À L’IA", 15, MUTED, True)
    text(draw, (W - 48, 30), f"SCÈNE {index + 1:02d} / {len(SCENES):02d}", 15, MUTED, False, "ra")
    if not custom:
        text(draw, (48, 72), scene["title"], 39, WHITE, True)
        text(draw, (48, 124), scene["subtitle"], 20, ORANGE)
        draw.line((48, 160, W - 48, 160), fill=(148, 163, 184, 45), width=1)
    for i in range(len(SCENES)):
        x = 48 + i * 24
        color = ORANGE if i == index else (71, 85, 105)
        draw.ellipse((x, H - 27, x + 8, H - 19), fill=rgba(color, 230 if i == index else 120))
    text(draw, (W - 48, H - 34), "COURT MÉTRAGE HD", 13, MUTED, False, "ra")
    return image


def card(draw, box, title_value, body, accent=ORANGE, alpha=255, active=False):
    x1, y1, x2, y2 = box
    fill = (20, 36, 58) if not active else (30, 48, 72)
    draw.rounded_rectangle(box, radius=18, fill=rgba(fill, alpha * 0.96), outline=rgba(accent, alpha * (0.9 if active else 0.35)), width=3 if active else 2)
    draw.rectangle((x1, y1 + 18, x1 + 5, y2 - 18), fill=rgba(accent, alpha))
    text(draw, (x1 + 24, y1 + 22), title_value, 20, accent, True, alpha=alpha)
    paragraph(draw, (x1 + 24, y1 + 58), body, x2 - x1 - 48, 17, WHITE, 6, alpha)


def render_ouverture(image, t, duration, scene):
    draw = ImageDraw.Draw(image, "RGBA")
    p = ease(t / 3.0)
    text(draw, (640, 128), "PHOENIX", 72, WHITE, True, "mm", 255 * p)
    text(draw, (640, 202), "Trouver son chemin avec les agents intelligents", 27, ORANGE, False, "mm", 255 * p)
    text(draw, (640, 246), "Un court métrage pédagogique d’après le chapitre 2", 18, MUTED, False, "mm", 255 * p)
    graph_alpha = 100 + 120 * ease((t - 1) / 4)
    progress = clamp((t - 2) / max(1, duration - 5))
    names = ["Yopougon", "Attécoubé", "Adjamé", "Plateau", "Treichville"]
    points = [(170, 450), (350, 450), (530, 450), (710, 450), (890, 450)]
    count = max(1, min(len(points), int(progress * len(points)) + 1))
    for a, b in zip(points, points[1:count]):
        draw.line((*a, *b), fill=rgba(ORANGE, graph_alpha), width=5)
    for i, ((x, y), name) in enumerate(zip(points, names)):
        color = ORANGE if i < count else (100, 120, 150)
        draw.ellipse((x - 20, y - 20, x + 20, y + 20), fill=rgba((15, 29, 48), graph_alpha), outline=rgba(color, graph_alpha), width=4)
        text(draw, (x, y + 36), name, 16, color, i < count, "mm", graph_alpha)
    if progress > 0.85:
        text(draw, (640, 590), "Yopougon  →  Treichville", 24, ORANGE, True, "mm", 255 * clamp((progress - 0.85) / 0.15))


def render_agent(image, t, duration, scene):
    draw = ImageDraw.Draw(image, "RGBA")
    center = (570, 390)
    radius = 145
    labels = [("PERCEVOIR", "Capteurs", -90, BLUE), ("DÉCIDER", "Choix rationnel", 30, ORANGE), ("AGIR", "Actionneurs", 150, TEAL)]
    for i, (label, sub, angle, color) in enumerate(labels):
        appear = ease((t - i * 1.2) / 1.5)
        a = math.radians(angle)
        x = center[0] + radius * math.cos(a)
        y = center[1] + radius * math.sin(a)
        draw.ellipse((x - 66, y - 66, x + 66, y + 66), fill=rgba((20, 36, 58), 245 * appear), outline=rgba(color, 255 * appear), width=4)
        text(draw, (x, y - 8), label, 17, color, True, "mm", 255 * appear)
        text(draw, (x, y + 20), sub, 14, WHITE, False, "mm", 255 * appear)
    draw.arc((center[0] - radius, center[1] - radius, center[0] + radius, center[1] + radius), start=0, end=360, fill=rgba(MUTED, 70), width=3)
    angle = (t * 38) % 360
    a = math.radians(angle)
    x = center[0] + radius * math.cos(a)
    y = center[1] + radius * math.sin(a)
    draw.ellipse((x - 9, y - 9, x + 9, y + 9), fill=rgba(ORANGE, 255))
    text(draw, center, "BOUCLE\nDE L’AGENT", 24, WHITE, True, "mm")
    card(draw, (940, 205, 1225, 340), "ENVIRONNEMENT", "La route, la maison ou la messagerie numérique.", BLUE, 230)
    card(draw, (940, 370, 1225, 505), "BUT", "Atteindre Treichville ou trier les messages.", ORANGE, 230)
    text(draw, (640, 620), "Un agent n’est pas forcément un robot : un filtre anti-spam en est un aussi.", 19, MUTED, False, "mm")


def render_formulation(image, t, duration, scene):
    draw = ImageDraw.Draw(image, "RGBA")
    cards = [
        ("ÉTAT", "Une photo du problème à un instant donné."),
        ("ÉTAT INITIAL", "La situation de départ : Yopougon."),
        ("ACTIONS", "Aller dans une commune voisine."),
        ("TEST DE BUT", "Être arrivé à Treichville."),
        ("COÛT", "1 par trajet entre deux communes."),
    ]
    boxes = [(55, 195, 415, 335), (460, 195, 820, 335), (865, 195, 1225, 335), (255, 375, 615, 515), (665, 375, 1025, 515)]
    active = min(4, int(clamp(t / max(1, duration - 3)) * 5))
    for i, ((title_value, body), box) in enumerate(zip(cards, boxes)):
        appear = ease((t - i * 1.1) / 1.2)
        card(draw, box, title_value, body, ORANGE if i == active else BLUE, 255 * appear, i == active)
    text(draw, (640, 585), "Solution = une suite d’actions   ·   Coût total = 1 + 1 = 2", 21, ORANGE, True, "mm")


def render_etats(image, t, duration, scene):
    draw = ImageDraw.Draw(image, "RGBA")
    p = t / max(1, duration)
    if p < 0.58:
        alpha = 255 * ease(p / 0.15)
        draw_graph(image, alpha=alpha)
        card(draw, (965, 205, 1225, 335), "GRAPHE", "Sommets = communes\nArêtes = routes", BLUE, alpha)
        card(draw, (965, 370, 1225, 505), "ESPACE DES ÉTATS", "Toutes les situations atteignables depuis le départ.", ORANGE, alpha)
    else:
        q = ease((p - 0.58) / 0.18)
        draw.rectangle((0, 165, W, H - 45), fill=(7, 15, 28, int(245 * q)))
        text(draw, (70, 205), "TAQUIN 3 × 3", 20, PURPLE, True, alpha=255 * q)
        count = int(10 + (181440 - 10) * q)
        text(draw, (70, 260), f"{count:,}".replace(",", " "), 54, WHITE, True, alpha=255 * q)
        text(draw, (70, 330), "états possibles", 24, MUTED, alpha=255 * q)
        for row in range(8):
            for col in range(18):
                threshold = (row * 18 + col) / 144
                if threshold < q:
                    x = 80 + col * 35
                    y = 410 + row * 25
                    draw.ellipse((x, y, x + 7, y + 7), fill=rgba(PURPLE, 180 * q))
        text(draw, (70, 625), "Impossible de tout dessiner : il faut une autre méthode pour explorer.", 20, ORANGE, True, alpha=255 * q)


BFS_STAGES = [
    (0.00, set(), {"Yopougon"}, ["Yopougon"]),
    (0.12, {"Yopougon"}, {"Attécoubé"}, ["Attécoubé"]),
    (0.24, {"Yopougon", "Attécoubé"}, {"Adjamé"}, ["Adjamé"]),
    (0.36, {"Yopougon", "Attécoubé", "Adjamé"}, {"Abobo", "Cocody", "Plateau"}, ["Abobo", "Cocody", "Plateau"]),
    (0.48, {"Yopougon", "Attécoubé", "Adjamé", "Abobo"}, {"Cocody", "Plateau"}, ["Cocody", "Plateau"]),
    (0.60, {"Yopougon", "Attécoubé", "Adjamé", "Abobo", "Cocody"}, {"Plateau", "Marcory"}, ["Plateau", "Marcory"]),
    (0.72, {"Yopougon", "Attécoubé", "Adjamé", "Abobo", "Cocody", "Plateau"}, {"Marcory", "Treichville"}, ["Marcory"]),
]


def render_bfs(image, t, duration, scene):
    draw = ImageDraw.Draw(image, "RGBA")
    p = t / max(1, duration)
    stage = BFS_STAGES[0]
    for candidate in BFS_STAGES:
        if p >= candidate[0]:
            stage = candidate
    _, treated, queue, queue_labels = stage
    states = {name: GREEN for name in treated}
    states.update({name: ORANGE for name in queue})
    path = BFS_PATH if p > 0.82 else []
    current = queue_labels[0] if queue_labels and p <= 0.82 else None
    draw_graph(image, states, path, current)
    draw.rounded_rectangle((950, 195, 1225, 565), radius=20, fill=(15, 29, 48, 235), outline=rgba(TEAL, 100), width=2)
    text(draw, (980, 225), "FILE  ·  FIFO", 21, TEAL, True)
    text(draw, (980, 260), "Premier entré, premier sorti", 15, MUTED)
    for i, name in enumerate(queue_labels):
        y = 310 + i * 48
        draw.rounded_rectangle((980, y, 1195, y + 36), radius=10, fill=rgba(ORANGE, 45), outline=rgba(ORANGE, 140), width=1)
        text(draw, (995, y + 18), name, 17, WHITE, False, "lm")
    if p > 0.78:
        alpha = 255 * ease((p - 0.78) / 0.12)
        text(draw, (640, 620), "4 trajets  ·  plus court chemin garanti en nombre d’actions", 21, TEAL, True, "mm", alpha)
    else:
        text(draw, (640, 620), "Explorer niveau par niveau, comme les ronds dans l’eau", 20, MUTED, False, "mm")


DFS_SEQUENCE = [
    ["Yopougon"],
    ["Yopougon", "Attécoubé"],
    ["Yopougon", "Attécoubé", "Adjamé"],
    ["Yopougon", "Attécoubé", "Adjamé", "Abobo"],
    ["Yopougon", "Attécoubé", "Adjamé"],
    ["Yopougon", "Attécoubé", "Adjamé", "Cocody"],
    ["Yopougon", "Attécoubé", "Adjamé", "Cocody", "Marcory"],
    ["Yopougon", "Attécoubé", "Adjamé", "Cocody", "Marcory", "Koumassi"],
    ["Yopougon", "Attécoubé", "Adjamé", "Cocody", "Marcory", "Koumassi", "Port-Bouët"],
    ["Yopougon", "Attécoubé", "Adjamé", "Cocody", "Marcory", "Koumassi"],
    ["Yopougon", "Attécoubé", "Adjamé", "Cocody", "Marcory"],
    DFS_PATH,
]


def render_dfs(image, t, duration, scene):
    draw = ImageDraw.Draw(image, "RGBA")
    p = t / max(1, duration)
    index = min(len(DFS_SEQUENCE) - 1, int(clamp(p / 0.86) * len(DFS_SEQUENCE)))
    stack = DFS_SEQUENCE[index]
    current = stack[-1]
    dead = set()
    if index >= 3:
        dead.add("Abobo")
    if index >= 8:
        dead.add("Port-Bouët")
    path = DFS_PATH if p > 0.88 else []
    states = {name: PURPLE for name in stack}
    draw_graph(image, states, path, current, dead)
    draw.rounded_rectangle((950, 195, 1225, 565), radius=20, fill=(15, 29, 48, 235), outline=rgba(PURPLE, 100), width=2)
    text(draw, (980, 225), "PILE  ·  LIFO", 21, PURPLE, True)
    text(draw, (980, 260), "Dernier entré, premier sorti", 15, MUTED)
    for i, name in enumerate(reversed(stack[-6:])):
        y = 310 + i * 42
        draw.rounded_rectangle((980, y, 1195, y + 32), radius=9, fill=rgba(PURPLE, 45), outline=rgba(PURPLE, 140), width=1)
        text(draw, (995, y + 16), name, 16, WHITE, False, "lm")
    text(draw, (1190, 300), "sommet", 12, MUTED, False, "ra")
    message = "5 trajets  ·  un chemin trouvé, pas nécessairement le plus court" if p > 0.86 else "Avancer, puis revenir en arrière quand on est bloqué"
    text(draw, (640, 620), message, 20, PURPLE if p > 0.86 else MUTED, p > 0.86, "mm")


def render_comparaison(image, t, duration, scene):
    draw = ImageDraw.Draw(image, "RGBA")
    rows = [
        ("Structure", "File", "Pile"),
        ("Exploration", "Niveau par niveau", "Un chemin jusqu’au bout"),
        ("Chemin ici", "4 trajets", "5 trajets"),
        ("Plus court garanti ?", "Oui", "Non"),
        ("Mémoire", "Élevée", "Faible"),
    ]
    x0, x1, x2, x3 = 55, 365, 790, 1225
    y = 195
    headers = [("", "BFS", TEAL), ("", "DFS", PURPLE)]
    draw.rounded_rectangle((x1, y, x2, y + 52), radius=12, fill=rgba(TEAL, 45), outline=rgba(TEAL, 150), width=2)
    draw.rounded_rectangle((x2, y, x3, y + 52), radius=12, fill=rgba(PURPLE, 45), outline=rgba(PURPLE, 150), width=2)
    text(draw, ((x1 + x2) / 2, y + 26), "BFS", 23, TEAL, True, "mm")
    text(draw, ((x2 + x3) / 2, y + 26), "DFS", 23, PURPLE, True, "mm")
    y += 68
    for i, (label, bfs, dfs) in enumerate(rows):
        appear = ease((t - i * 0.8) / 1.0)
        alpha = 255 * appear
        draw.rounded_rectangle((x0, y, x3, y + 58), radius=10, fill=(20, 36, 58, int(210 * appear)), outline=(148, 163, 184, int(35 * appear)), width=1)
        text(draw, (x0 + 20, y + 29), label, 18, MUTED, True, "lm", alpha)
        text(draw, ((x1 + x2) / 2, y + 29), bfs, 18, TEAL, i in (2, 3), "mm", alpha)
        text(draw, ((x2 + x3) / 2, y + 29), dfs, 18, PURPLE, i in (2, 3), "mm", alpha)
        y += 68
    text(draw, (640, 620), "Dans les deux cas : marquer les états déjà vus pour ne pas tourner en rond.", 19, ORANGE, True, "mm")


def render_heuristique(image, t, duration, scene):
    draw = ImageDraw.Draw(image, "RGBA")
    p = t / max(1, duration)
    if p < 0.42:
        q = ease(p / 0.15)
        text(draw, (70, 205), "EXPLOSION COMBINATOIRE", 22, RED, True, alpha=255 * q)
        for row in range(10):
            for col in range(24):
                threshold = (row * 24 + col) / 240
                if threshold < q:
                    x = 75 + col * 48
                    y = 270 + row * 32
                    draw.ellipse((x, y, x + 8, y + 8), fill=rgba(RED if threshold > 0.7 else PURPLE, 150))
        text(draw, (70, 625), "Plus de possibilités que l’on ne peut en explorer une à une.", 20, MUTED, alpha=255 * q)
    else:
        q = ease((p - 0.42) / 0.15)
        draw.rectangle((0, 165, W, H - 45), fill=(7, 15, 28, int(245 * q)))
        local_pos = {"Adjamé": (180, 390), "Abobo": (180, 230), "Plateau": (520, 390), "Treichville": (850, 390)}
        for name, (x, y) in local_pos.items():
            color = ORANGE if name in ("Adjamé", "Treichville") else (BLUE if name == "Plateau" else RED)
            draw.ellipse((x - 24, y - 24, x + 24, y + 24), fill=rgba((20, 36, 58), 255 * q), outline=rgba(color, 255 * q), width=4)
            text(draw, (x, y + 42), name, 18, color, True, "mm", 255 * q)
        draw.line((180, 390, 520, 390, 850, 390), fill=rgba(BLUE, 180 * q), width=4)
        for x in range(220, 840, 35):
            draw.line((x, 350, x + 18, 350), fill=rgba(ORANGE, 220 * q), width=3)
        text(draw, (350, 320), "Plateau : bonne direction probable", 17, BLUE, False, "mm", 255 * q)
        text(draw, (180, 180), "Abobo : s’éloigne", 17, RED, False, "mm", 255 * q)
        card(draw, (970, 205, 1225, 345), "HEURISTIQUE", "Une estimation rapide de la distance jusqu’au but.", ORANGE, 255 * q)
        card(draw, (970, 375, 1225, 515), "A ÉTOILE", "f(n) = g(n) + h(n)\nCoût parcouru + estimation.", TEAL, 255 * q)
        text(draw, (640, 620), "Un indice guide la recherche ; il ne garantit pas la bonne direction.", 20, ORANGE, True, "mm", 255 * q)


def render_conclusion(image, t, duration, scene):
    draw = ImageDraw.Draw(image, "RGBA")
    p = ease(t / 2.5)
    text(draw, (640, 105), "À VOUS DE TRACER VOTRE CHEMIN", 42, WHITE, True, "mm", 255 * p)
    text(draw, (640, 155), "Les cinq idées à retenir", 22, ORANGE, False, "mm", 255 * p)
    items = [
        ("AGENT", "Percevoir · décider · agir", BLUE),
        ("PROBLÈME", "État · départ · actions · but · coût", ORANGE),
        ("BFS", "En largeur · plus court garanti", TEAL),
        ("DFS", "En profondeur · moins de mémoire", PURPLE),
        ("HEURISTIQUE", "Un indice pour guider", GREEN),
    ]
    for i, (title_value, body, color) in enumerate(items):
        appear = ease((t - i * 0.7) / 1.0)
        x = 90 + (i % 2) * 570
        y = 205 + (i // 2) * 105
        if i == 4:
            x = 375
        draw.rounded_rectangle((x, y, x + 540, y + 82), radius=16, fill=(20, 36, 58, int(235 * appear)), outline=rgba(color, 160 * appear), width=2)
        text(draw, (x + 20, y + 22), title_value, 17, color, True, alpha=255 * appear)
        text(draw, (x + 20, y + 52), body, 17, WHITE, alpha=255 * appear)
    progress = clamp((t - 3) / max(1, duration - 6))
    points = [(170, 585), (360, 585), (550, 585), (740, 585), (930, 585), (1120, 585)]
    for a, b in zip(points, points[1:]):
        draw.line((*a, *b), fill=rgba(ORANGE, 180), width=4)
    count = max(1, int(progress * len(points)))
    for i, (x, y) in enumerate(points[:count]):
        draw.ellipse((x - 10, y - 10, x + 10, y + 10), fill=rgba(ORANGE, 255))
    text(draw, (640, 645), "Source : Initiation à l’IA, chapitre 2 — Dr N’Golo Konaté · UFHB", 15, MUTED, False, "mm")
    text(draw, (640, 670), "Voix off française · Animation et montage HD", 14, MUTED, False, "mm")


RENDERERS = {
    "ouverture": render_ouverture,
    "agent": render_agent,
    "formulation": render_formulation,
    "etats": render_etats,
    "bfs": render_bfs,
    "dfs": render_dfs,
    "comparaison": render_comparaison,
    "heuristique": render_heuristique,
    "conclusion": render_conclusion,
}


async def synthesize(scene, path):
    communicate = edge_tts.Communicate(scene["narration"], VOICE, rate=RATE)
    with path.open("wb") as handle:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                handle.write(chunk["data"])


def audio_duration(path):
    result = subprocess.run([FFMPEG, "-i", str(path)], capture_output=True, text=True)
    match = re.search(r"Duration: (\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
    if not match:
        raise RuntimeError(f"Durée illisible pour {path}")
    hours, minutes, seconds = match.groups()
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def srt_time(value):
    milliseconds = int(round(value * 1000))
    hours, milliseconds = divmod(milliseconds, 3600000)
    minutes, milliseconds = divmod(milliseconds, 60000)
    seconds, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{milliseconds:03d}"


def sentences(value):
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", value) if part.strip()]


def make_srt(timings):
    entries = []
    counter = 1
    offset = 0.0
    for scene, timing in zip(SCENES, timings):
        parts = sentences(scene["narration"])
        total_words = sum(len(part.split()) for part in parts)
        cursor = offset + 0.6
        for part in parts:
            duration = timing["audio"] * len(part.split()) / total_words
            entries.append(f"{counter}\n{srt_time(cursor)} --> {srt_time(cursor + duration)}\n{part}\n")
            counter += 1
            cursor += duration
        offset += timing["duration"]
    (ROOT / "Phoenix_Agents_HD.srt").write_text("\n".join(entries), encoding="utf-8")


def render_scene(scene, index, audio, duration):
    output = BUILD / f"scene-{index + 1:02d}.mp4"
    base = base_scene(scene, index, scene["id"] in ("ouverture", "conclusion"))
    renderer = RENDERERS[scene["id"]]
    command = [
        FFMPEG, "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(audio),
        "-af", f"adelay=600:all=1,apad=pad_dur=3",
        "-t", f"{duration:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-tune", "animation", "-crf", "21",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", str(output),
    ]
    process = subprocess.Popen(command, stdin=subprocess.PIPE)
    frames = int(round(duration * FPS))
    fade_frames = int(0.55 * FPS)
    try:
        for frame_index in range(frames):
            t = frame_index / FPS
            image = base.copy()
            renderer(image, t, duration, scene)
            if frame_index < fade_frames:
                image = Image.blend(BLACK, image, (frame_index + 1) / fade_frames)
            if frame_index >= frames - fade_frames:
                image = Image.blend(BLACK, image, (frames - frame_index) / fade_frames)
            process.stdin.write(image.tobytes())
    finally:
        process.stdin.close()
    code = process.wait()
    if code:
        raise RuntimeError(f"Échec du rendu de la scène {index + 1}")
    return output


async def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    timings = []
    scene_files = []
    offset = 0.0
    for index, scene in enumerate(SCENES):
        audio = BUILD / f"voice-{index + 1:02d}.mp3"
        if not audio.exists():
            print(f"Voix off {index + 1}/{len(SCENES)} : {scene['title']}", flush=True)
            await synthesize(scene, audio)
        duration_audio = audio_duration(audio)
        duration = duration_audio + 2.0
        timings.append({"audio": duration_audio, "duration": duration, "offset": offset})
        offset += duration
        scene_file = render_scene(scene, index, audio, duration)
        scene_files.append(scene_file)
        print(f"Scène {index + 1}/{len(SCENES)} : {duration:.1f} s", flush=True)
    make_srt(timings)
    concat = BUILD / "concat.txt"
    concat.write_text("".join(f"file '{path}'\n" for path in scene_files), encoding="utf-8")
    joined = BUILD / "joined.mp4"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(concat), "-c", "copy", str(joined)], check=True)
    final = ROOT / "Phoenix_Agents_HD.mp4"
    subprocess.run([
        FFMPEG, "-y", "-loglevel", "error", "-i", str(joined), "-i", str(ROOT / "Phoenix_Agents_HD.srt"),
        "-map", "0:v:0", "-map", "0:a:0", "-map", "1:0", "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text",
        "-metadata", "title=Phoenix — Trouver son chemin avec les agents intelligents",
        "-metadata", "artist=Court métrage pédagogique",
        "-metadata:s:s:0", "language=fra", "-disposition:s:0", "0", "-movflags", "+faststart", str(final),
    ], check=True)
    print(f"Vidéo finale : {final}", flush=True)
    print(f"Durée totale : {offset:.1f} s", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
