#!/usr/bin/env python3
"""Build the Raven Queen monastery maps as watabou One Page Dungeon JSON for Dungeon Scrawl.

    uv run --with pillow python dm-docs/maps/raven-monastery/build_maps.py

Writes level-N-*.json (Dungeon Scrawl: Plugins > Import One Page Dungeon, one level per
layer) and a level-N-*.png preview of each. Grid is 1 cell = 5 ft; x grows east, y grows
south. Rects are room interiors. Shapes that touch merge into one floor, so rooms that
should stay separate need a 1-cell wall gap, and every door sits in such a gap.
"""

from __future__ import annotations

import json
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

OUT = Path(__file__).parent
VERSION = "1.2.7"  # One Page Dungeon release whose export format this mirrors

# Door types, as numbered in watabou's Dungeon.js
EMPTY, NORMAL, ARCHWAY, STAIRS, PORTCULLIS, SPECIAL, SECRET, BARRED, EXIT, STEPS = range(10)
N, S, E, W = (0, -1), (0, 1), (1, 0), (-1, 0)


@dataclass
class Shape:
    x: int
    y: int
    w: int
    h: int
    round: bool = False

    def contains(self, cx: int, cy: int) -> bool:
        px, py = cx + 0.5, cy + 0.5
        if self.round:
            r = self.w / 2
            return (px - self.x - r) ** 2 + (py - self.y - r) ** 2 <= r * r
        return self.x <= cx < self.x + self.w and self.y <= cy < self.y + self.h


@dataclass
class Level:
    slug: str
    title: str
    story: str
    width: int
    height: int
    caves: bool = False  # rooms may merge without doors
    shapes: list[Shape] = field(default_factory=list)
    doors: list[tuple[int, int, tuple[int, int], int]] = field(default_factory=list)
    notes: list[tuple[str, str, float, float]] = field(default_factory=list)
    columns: list[tuple[float, float]] = field(default_factory=list)
    water: set[tuple[int, int]] = field(default_factory=set)

    def rect(self, x: int, y: int, w: int, h: int) -> None:
        self.shapes.append(Shape(x, y, w, h))

    def circle(self, x: int, y: int, d: int) -> None:
        self.shapes.append(Shape(x, y, d, d, True))

    def blob(self, *parts: tuple[float, float, int]) -> None:
        """A cave chamber: overlapping circles given as (centre x, centre y, diameter)."""
        for cx, cy, d in parts:
            self.circle(math.floor(cx - d / 2 + 0.5), math.floor(cy - d / 2 + 0.5), d)

    def tunnel(self, points: list[tuple[float, float]], widths: tuple[int, ...] = (3,), step: float = 1.2) -> None:
        """A winding cave passage: circles strung along a polyline, cycling through widths."""
        i = 0
        for (ax, ay), (bx, by) in zip(points, points[1:]):
            n = max(1, round(math.hypot(bx - ax, by - ay) / step))
            for k in range(n + 1):
                t = k / n
                self.blob((ax + t * (bx - ax), ay + t * (by - ay), widths[i % len(widths)]))
                i += 1

    def door(self, x: int, y: int, d: tuple[int, int], kind: int = NORMAL) -> None:
        self.doors.append((x, y, d, kind))

    def note(self, ref: str, text: str, x: float, y: float) -> None:
        self.notes.append((ref, text, x, y))

    def in_room(self, cx: int, cy: int) -> bool:
        return any(s.contains(cx, cy) for s in self.shapes)

    def is_floor(self, cx: int, cy: int) -> bool:
        return self.in_room(cx, cy) or any((cx, cy) == (d[0], d[1]) for d in self.doors)

    def column_row(self, x0: int, x1: int, y: int, step: int = 2) -> None:
        self.columns += [(x, y) for x in range(x0, x1 + 1, step)]

    def column_col(self, x: int, y0: int, y1: int, step: int = 2) -> None:
        self.columns += [(x, y) for y in range(y0, y1 + 1, step)]

    def column_ring(self, cx: float, cy: float, r: float, n: int) -> None:
        for i in range(n):
            a = (i + 0.5) / n * 2 * math.pi
            self.columns.append((round(cx + r * math.cos(a), 2), round(cy + r * math.sin(a), 2)))

    def flood(self, x: int, y: int, w: int, h: int) -> None:
        self.water |= {(cx, cy) for cx in range(x, x + w) for cy in range(y, y + h) if self.in_room(cx, cy)}

    def flood_circle(self, cx: float, cy: float, r: float) -> None:
        for x in range(int(cx - r) - 1, int(cx + r) + 2):
            for y in range(int(cy - r) - 1, int(cy + r) + 2):
                if (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= r * r and self.in_room(x, y):
                    self.water.add((x, y))

    def river(self, points: list[tuple[float, float]], radius: float) -> None:
        for x in range(self.width):
            for y in range(self.height):
                if self.in_room(x, y) and _dist_to_path(x + 0.5, y + 0.5, points) <= radius:
                    self.water.add((x, y))

    def to_json(self) -> dict:
        rects: list[dict] = []
        for s in self.shapes:
            r = {"x": s.x, "y": s.y, "w": s.w, "h": s.h}
            if s.round:
                r["rotunda"] = True
            rects.append(r)
        rects += [{"x": x, "y": y, "w": 1, "h": 1} for x, y, _, _ in self.doors]
        return {
            "version": VERSION,
            "title": self.title,
            "story": self.story,
            "rects": rects,
            "doors": [{"x": x, "y": y, "dir": {"x": d[0], "y": d[1]}, "type": k} for x, y, d, k in self.doors],
            "notes": [{"text": t, "ref": r, "pos": {"x": x, "y": y}} for r, t, x, y in self.notes],
            "columns": [{"x": x, "y": y} for x, y in self.columns],
            "water": [{"x": x, "y": y} for x, y in sorted(self.water)],
        }


def _dist_to_path(px: float, py: float, pts: list[tuple[float, float]]) -> float:
    best = math.inf
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        dx, dy = bx - ax, by - ay
        t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
        best = min(best, math.hypot(px - ax - t * dx, py - ay - t * dy))
    return best


# --------------------------------------------------------------------------- validation


def validate(lv: Level) -> list[str]:
    problems = []
    for x, y, (dx, dy), kind in lv.doors:
        tag = f"door ({x},{y})"
        if lv.in_room(x, y):
            problems.append(f"{tag} sits inside a room, not in a wall gap")
        ahead, behind = lv.is_floor(x + dx, y + dy), lv.is_floor(x - dx, y - dy)
        if kind in (STAIRS, EXIT):
            if not (ahead or behind):
                problems.append(f"{tag} touches no floor")
        elif not (ahead and behind):
            problems.append(f"{tag} lacks floor on both sides")
        if lv.is_floor(x + dy, y + dx) or lv.is_floor(x - dy, y - dx):
            problems.append(f"{tag} has floor beside it, so it is not in a wall")
    for s in lv.shapes:
        if s.x < 0 or s.y < 0 or s.x + s.w > lv.width or s.y + s.h > lv.height:
            problems.append(f"shape {s} leaves the {lv.width}x{lv.height} map")
    # Without doors, each labelled room should be its own floor region; with them, all one.
    walls_only = _regions(lv, through_doors=False)
    joined = _regions(lv, through_doors=True)
    owners: dict[int, str] = {}
    for ref, _, nx, ny in lv.notes:
        cell = (int(nx), int(ny))
        if cell not in joined:
            problems.append(f"note {ref} is not on floor")
            continue
        region = walls_only[cell]
        if not lv.caves and region in owners:
            problems.append(f"rooms {owners[region]} and {ref} have merged (no wall between them)")
        owners.setdefault(region, ref)
    if len(set(joined.values())) > 1:
        problems.append(f"map has {len(set(joined.values()))} disconnected floor regions")
    return problems


def _regions(lv: Level, through_doors: bool) -> dict[tuple[int, int], int]:
    cells = {(x, y) for x in range(-1, lv.width + 1) for y in range(-1, lv.height + 1) if lv.in_room(x, y)}
    if through_doors:
        cells |= {(d[0], d[1]) for d in lv.doors}
    label: dict[tuple[int, int], int] = {}
    for start in cells:
        if start in label:
            continue
        rid, stack = len(label), [start]
        label[start] = rid
        while stack:
            cx, cy = stack.pop()
            for nb in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                if nb in cells and nb not in label:
                    label[nb] = rid
                    stack.append(nb)
    return label


# --------------------------------------------------------------------------- preview

PX = 22
PAPER, WALL, FLOOR = (233, 223, 200), (40, 34, 31), (251, 248, 240)
GRID, WATER, WOOD, INK = (150, 140, 125), (120, 170, 200), (140, 95, 55), (60, 20, 20)


def _font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", size)
    except OSError:
        return ImageFont.load_default(size=size)


def render(lv: Level, path: Path) -> None:
    w, h = (lv.width + 2) * PX, (lv.height + 2) * PX
    off = PX  # one-cell margin
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    for s in lv.shapes:
        box = [off + s.x * PX, off + s.y * PX, off + (s.x + s.w) * PX - 1, off + (s.y + s.h) * PX - 1]
        (md.ellipse if s.round else md.rectangle)(box, fill=255)
    for x, y, _, _ in lv.doors:
        md.rectangle([off + x * PX, off + y * PX, off + (x + 1) * PX - 1, off + (y + 1) * PX - 1], fill=255)

    img = Image.new("RGB", (w, h), PAPER)
    img.paste(WALL, mask=mask.filter(ImageFilter.MaxFilter(9)))
    img.paste(FLOOR, mask=mask)

    water = Image.new("L", (w, h), 0)
    wd = ImageDraw.Draw(water)
    for x, y in lv.water:
        wd.rectangle([off + x * PX, off + y * PX, off + (x + 1) * PX - 1, off + (y + 1) * PX - 1], fill=200)
    img.paste(WATER, mask=ImageChops.multiply(water, mask))

    grid = Image.new("L", (w, h), 0)
    gd = ImageDraw.Draw(grid)
    for gx in range(lv.width + 1):
        gd.line([off + gx * PX, 0, off + gx * PX, h], fill=90)
    for gy in range(lv.height + 1):
        gd.line([0, off + gy * PX, w, off + gy * PX], fill=90)
    img.paste(GRID, mask=ImageChops.multiply(grid, mask))

    d = ImageDraw.Draw(img)
    for cx, cy in lv.columns:
        r = PX * 0.3
        d.ellipse([off + cx * PX - r, off + cy * PX - r, off + cx * PX + r, off + cy * PX + r], fill=WALL)
    small = _font(int(PX * 0.6))
    for x, y, (dx, dy), kind in lv.doors:
        cx, cy = off + (x + 0.5) * PX, off + (y + 0.5) * PX
        along, across = (PX * 0.18, PX * 0.45) if dx else (PX * 0.45, PX * 0.18)
        if kind in (NORMAL, BARRED, SPECIAL):
            d.rectangle([cx - along, cy - across, cx + along, cy + across], fill=WOOD, outline=WALL)
            if kind == BARRED:
                d.line([cx - along * 2.2, cy - across * 1.1, cx + along * 2.2, cy + across * 1.1], fill=WALL, width=3)
        elif kind == SECRET:
            d.rectangle([off + x * PX, off + y * PX, off + (x + 1) * PX - 1, off + (y + 1) * PX - 1], fill=WALL)
            d.text((cx, cy), "S", fill=(255, 210, 60), font=small, anchor="mm")
        elif kind == PORTCULLIS:
            for i in (-0.3, 0, 0.3):
                px_, py_ = (cx, cy + i * PX) if dx else (cx + i * PX, cy)
                d.ellipse([px_ - 2, py_ - 2, px_ + 2, py_ + 2], fill=WALL)
        elif kind in (STAIRS, STEPS):
            for i in range(-2, 3):
                if dx:
                    d.line([cx + i * PX * 0.18, cy - PX * 0.45, cx + i * PX * 0.18, cy + PX * 0.45], fill=WALL, width=2)
                else:
                    d.line([cx - PX * 0.45, cy + i * PX * 0.18, cx + PX * 0.45, cy + i * PX * 0.18], fill=WALL, width=2)
        elif kind == EXIT:
            d.text((cx, cy), "▲" if dy < 0 else "▼" if dy > 0 else "▶" if dx > 0 else "◀", fill=INK, font=small, anchor="mm")
    label = _font(int(PX * 0.62))
    for ref, _, nx, ny in lv.notes:
        cx, cy = off + nx * PX, off + ny * PX
        r = PX * 0.55
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=FLOOR, outline=INK, width=2)
        d.text((cx, cy), ref, fill=INK, font=label, anchor="mm")

    # Title band and key panel beside the map.
    panel_w, band_h = 340, 44
    sheet = Image.new("RGB", (w + panel_w, h + band_h), PAPER)
    sheet.paste(img, (0, band_h))
    sd = ImageDraw.Draw(sheet)
    sd.text((PX, band_h // 2), lv.title, fill=INK, font=_font(22), anchor="lm")
    key_font = _font(14)
    ty = band_h + PX
    for ref, text, _, _ in lv.notes:
        sd.text((w + 8, ty), f"{ref}. {text}", fill=INK, font=key_font)
        ty += 22
    sd.text((w + 8, ty + 12), "1 square = 5 ft", fill=INK, font=key_font)
    sheet.save(path)


# --------------------------------------------------------------------------- level 1


def caves() -> Level:
    lv = Level(
        "level-1-caves",
        "Level 1: The Weeping Caves",
        "A river cave beneath the monastery. Slick stone, false passages, and something living in the dark.",
        64, 50, caves=True,
    )
    # 1 Cave Mouth: the river spills out to the valley.
    lv.blob((28, 41, 10), (35, 40, 9), (31, 44, 8), (23, 39, 6))
    lv.door(31, 48, S, EXIT)
    # 2 River Gallery: a narrow gorge with slick banks.
    lv.tunnel([(31, 37), (33, 33), (31, 29), (32, 25)], (4, 5, 4, 3))
    lv.blob((28.5, 31, 5))
    # 3 Drowned Sump: a black pool off the gallery.
    lv.tunnel([(34, 32), (38, 31)], (3,))
    lv.blob((42, 31, 7), (41, 34, 4))
    # 4 The Three Throats: a junction cavern where echoes lie.
    lv.blob((31, 20, 9), (28, 22, 6), (34.5, 18, 6), (32, 24, 5))
    # 5 Glowcap Grotto, through the east throat.
    lv.tunnel([(35, 21), (39, 22.5), (43, 20)], (3, 4))
    lv.blob((47, 18, 9), (51, 22, 7), (50, 13, 6), (44.5, 23, 5), (53, 17, 4))
    # 6 Weeping Alcove; the Deep Way hides behind its flowstone.
    lv.tunnel([(54, 18), (56, 17)], (3,))
    lv.rect(56, 15, 4, 5)
    lv.blob((57, 18.5, 4))
    lv.door(60, 17, E, SECRET)
    lv.rect(61, 13, 1, 5)
    lv.door(61, 12, N, STAIRS)
    lv.rect(60, 9, 3, 3)
    # 7 Kobold Blind, down the west throat; a raised ledge watches the passage.
    lv.tunnel([(27, 22), (22, 23.5), (17, 22)], (3, 4))
    lv.blob((11, 21, 8), (6.5, 20, 5), (11, 17, 4))
    # 8 Guano Slope, and the crawl back to the cave mouth.
    lv.tunnel([(11, 24), (12.5, 27)], (3,))
    lv.blob((12, 30, 7), (15, 33.5, 5))
    lv.tunnel([(16.5, 35.5), (20, 37.5), (23, 38.5)], (2, 3))
    # 9 The Wormways: a loop between the throats and the chasm, plus the Swallow.
    lv.tunnel([(27.5, 17), (24.5, 15), (22, 12.5), (19.5, 13), (17.5, 10.5)], (3, 2, 3))
    lv.tunnel([(24.5, 15), (23.5, 19), (22, 23)], (2, 3))
    lv.tunnel([(19.5, 13), (15, 12), (11.5, 11.5)], (2,))  # the Swallow: a false draft, a dead end
    # 10 Falls of Sorrow: the river pours from above.
    lv.tunnel([(31, 11), (31, 15)], (4,))
    lv.blob((31, 6, 9), (36, 7, 6), (27.5, 5, 5))
    # 11 Split Chasm, reached by a wet ledge from the falls.
    lv.tunnel([(24, 7), (26, 6)], (3,))
    lv.blob((17, 6, 7), (21.5, 7, 5), (13.5, 6.5, 4))
    # 12 Monks' Stair: worked stone, up to the catacombs.
    lv.rect(9, 5, 3, 2)
    lv.rect(3, 3, 6, 5)
    lv.door(5, 2, N, STAIRS)

    lv.river([(31, 2.5), (31.5, 8), (31, 13), (30.5, 18), (31.5, 23), (32.5, 28), (31.5, 33),
              (32, 38), (31.5, 43), (31.5, 49)], 1.3)
    lv.flood_circle(31, 5, 2.6)  # plunge pool
    lv.flood_circle(42, 31.5, 3.4)  # sump

    lv.note("1", "Cave Mouth", 27, 42)
    lv.note("2", "River Gallery", 28.5, 31)
    lv.note("3", "Drowned Sump", 42, 31.5)
    lv.note("4", "The Three Throats", 33.5, 20.5)
    lv.note("5", "Glowcap Grotto", 48, 18)
    lv.note("6", "Weeping Alcove", 58, 16.5)
    lv.note("7", "Kobold Blind", 10, 21.5)
    lv.note("8", "Guano Slope", 12, 30)
    lv.note("9", "The Wormways", 22, 12.5)
    lv.note("10", "Falls of Sorrow", 35.5, 7)
    lv.note("11", "Split Chasm", 17, 6)
    lv.note("12", "Monks' Stair", 6, 5.5)
    lv.note("D", "The Deep Way", 61.5, 10.5)
    return lv


# --------------------------------------------------------------------------- level 2


def catacombs() -> Level:
    lv = Level(
        "level-2-catacombs",
        "Level 2: The Catacombs of the Folded Wings",
        "Ancient burial halls of the order, desecrated. The dead walk, and an abbess bars the way up.",
        64, 52,
    )
    # 1 Ossuary Landing (stairs down to the caves).
    lv.rect(3, 43, 8, 6)
    lv.door(6, 49, S, STAIRS)
    lv.door(11, 45, E, ARCHWAY)
    lv.rect(12, 45, 8, 2)
    lv.door(20, 45, E, EMPTY)
    # 2 Gallery of the Novices.
    lv.rect(21, 44, 20, 4)
    lv.column_row(22, 40, 45)
    lv.column_row(22, 40, 47)
    # 3 Hall of Bones.
    lv.rect(24, 34, 10, 9)
    lv.door(28, 43, N, ARCHWAY)
    # 6 Weeping Crypts (flooded), between the landing and the Hall of Bones.
    lv.rect(8, 34, 12, 8)
    lv.door(9, 42, N, ARCHWAY)
    lv.door(20, 37, E, EMPTY)
    lv.rect(21, 37, 2, 1)
    lv.door(23, 37, E, ARCHWAY)
    lv.flood(8, 34, 12, 8)
    lv.flood(21, 37, 2, 1)
    # 4 Desecrated Shrine.
    lv.rect(26, 22, 11, 9)
    lv.door(30, 31, N, ARCHWAY)
    lv.rect(30, 32, 1, 1)
    lv.door(30, 33, N, NORMAL)
    # Niche Warren: burial-niche passages west of the shrine.
    lv.door(25, 26, E, ARCHWAY)
    lv.rect(16, 26, 9, 1)
    lv.rect(16, 18, 1, 15)
    lv.door(16, 17, N, EMPTY)
    lv.door(16, 33, N, EMPTY)
    # 5 Embalmers' Hall, reached from the novices' gallery and the Hall of Bones.
    lv.rect(46, 30, 9, 8)
    lv.door(41, 45, E, ARCHWAY)
    lv.rect(42, 45, 8, 1)
    lv.rect(49, 39, 1, 6)
    lv.door(49, 38, N, NORMAL)
    lv.door(34, 38, E, ARCHWAY)
    lv.rect(35, 38, 10, 1)
    lv.rect(44, 33, 1, 5)
    lv.door(45, 33, E, NORMAL)
    # 7 Charnel Pit.
    lv.circle(45, 15, 11)
    lv.door(50, 26, N, ARCHWAY)
    lv.rect(50, 27, 1, 2)
    lv.door(50, 29, N, NORMAL)
    # 8 Brothers' Long Gallery.
    lv.rect(14, 13, 24, 4)
    lv.column_row(15, 37, 14)
    lv.column_row(15, 37, 16)
    lv.door(31, 21, N, ARCHWAY)
    lv.rect(31, 18, 1, 3)
    lv.door(31, 17, N, ARCHWAY)
    lv.door(38, 15, E, ARCHWAY)
    lv.rect(39, 15, 5, 1)
    lv.rect(43, 16, 1, 5)
    lv.door(44, 20, E, ARCHWAY)
    # 9 Choir of the Silent.
    lv.rect(36, 3, 10, 7)
    lv.door(37, 12, N, ARCHWAY)
    lv.rect(37, 11, 1, 1)
    lv.door(37, 10, N, ARCHWAY)
    # 13 Sepulchre of the Abbesses (miniboss), with the stair up to the basement.
    lv.door(46, 6, E, NORMAL)
    lv.rect(47, 6, 2, 1)
    lv.door(49, 6, E, ARCHWAY)
    lv.circle(50, 1, 13)
    lv.column_ring(56.5, 7.5, 4.6, 10)
    lv.door(56, 0, N, STAIRS)
    # 10 Reliquary.
    lv.door(13, 15, W, ARCHWAY)
    lv.rect(8, 15, 5, 1)
    lv.rect(8, 16, 1, 3)
    lv.door(8, 19, S, NORMAL)
    lv.rect(4, 20, 8, 7)
    # 11 Collapsed Stair, between the reliquary and the crypts.
    lv.door(9, 27, S, EMPTY)
    lv.rect(9, 28, 1, 1)
    lv.rect(8, 29, 4, 3)
    lv.rect(9, 32, 1, 1)
    lv.door(9, 33, S, EMPTY)
    # 12 The Name-Grave, behind the reliquary's raven.
    lv.door(5, 19, N, SECRET)
    lv.rect(5, 11, 1, 8)
    lv.door(5, 10, N, ARCHWAY)
    lv.rect(3, 4, 7, 6)

    lv.note("1", "Ossuary Landing", 7, 46)
    lv.note("2", "Gallery of the Novices", 31, 46)
    lv.note("3", "Hall of Bones", 29, 38.5)
    lv.note("4", "Desecrated Shrine", 31.5, 26.5)
    lv.note("5", "Embalmers' Hall", 50.5, 34)
    lv.note("6", "Weeping Crypts", 14, 38)
    lv.note("7", "Charnel Pit", 50.5, 20.5)
    lv.note("8", "Brothers' Long Gallery", 24, 15)
    lv.note("9", "Choir of the Silent", 41, 6.5)
    lv.note("10", "Reliquary", 8, 23.5)
    lv.note("11", "Collapsed Stair", 10, 30.5)
    lv.note("12", "The Name-Grave", 6.5, 7)
    lv.note("13", "Sepulchre of the Abbesses", 56.5, 7.5)
    return lv


# --------------------------------------------------------------------------- level 3


def basement() -> Level:
    lv = Level(
        "level-3-basement",
        "Level 3: The Undercroft",
        "The monastery's cellars. Supplies, quiet, and the first signs of what waits upstairs.",
        32, 26,
    )
    # 1 Undercroft Landing (stairs down to the catacombs).
    lv.rect(2, 18, 6, 5)
    lv.door(4, 23, S, STAIRS)
    # 2 Storeroom.
    lv.door(8, 20, E, NORMAL)
    lv.rect(9, 16, 8, 7)
    # 3 Cistern.
    lv.door(17, 19, E, ARCHWAY)
    lv.rect(18, 15, 8, 8)
    lv.flood(20, 17, 4, 4)
    # 4 Root & Wine Cellar.
    lv.door(4, 17, N, NORMAL)
    lv.rect(2, 10, 6, 7)
    # 5 Chandlery.
    lv.door(12, 15, N, NORMAL)
    lv.door(8, 12, E, NORMAL)
    lv.rect(9, 10, 8, 5)
    # 6 Quiet Shrine (short-rest refuge).
    lv.door(21, 14, N, NORMAL)
    lv.rect(19, 8, 6, 6)
    lv.columns += [(20, 9), (23, 9)]
    # 7 Penitents' Cells.
    lv.door(26, 18, E, NORMAL)
    lv.rect(27, 16, 4, 6)
    # 8 Servants' Stair, up to the deserted wing.
    lv.door(13, 9, N, NORMAL)
    lv.rect(10, 4, 6, 5)
    lv.door(12, 3, N, STAIRS)

    lv.note("1", "Undercroft Landing", 5, 20.5)
    lv.note("2", "Storeroom", 13, 19.5)
    lv.note("3", "Cistern", 22, 16)
    lv.note("4", "Root & Wine Cellar", 5, 13.5)
    lv.note("5", "Chandlery", 13, 12.5)
    lv.note("6", "Quiet Shrine", 22, 11.5)
    lv.note("7", "Penitents' Cells", 29, 19)
    lv.note("8", "Servants' Stair", 13, 6.5)
    return lv


# --------------------------------------------------------------------------- level 4


def monastery() -> Level:
    lv = Level(
        "level-4-monastery",
        "Level 4: The Monastery of the Folded Wings",
        "A vast mountainside monastery, mostly abandoned. The south face looks out over the river valley.",
        96, 60,
    )
    # 1 Servants' Stairhead (stairs down to the undercroft).
    lv.rect(6, 38, 5, 5)
    lv.door(8, 43, S, STAIRS)
    lv.door(11, 40, E, NORMAL)
    # 2 Old Cloister and its dead garth.
    lv.rect(12, 26, 17, 17)
    lv.column_row(15, 26, 29)
    lv.column_row(15, 26, 39)
    lv.column_col(15, 31, 37)
    lv.column_col(26, 31, 37)
    # 3 Mortuary.
    lv.rect(3, 24, 8, 10)
    lv.door(11, 28, E, NORMAL)
    # 5 Abandoned Infirmary.
    lv.rect(12, 12, 13, 10)
    lv.door(18, 22, N, NORMAL)
    lv.rect(18, 23, 1, 2)
    lv.door(18, 25, N, ARCHWAY)
    # 4 Old Dormitory (the disused cloisters).
    lv.rect(2, 8, 7, 13)
    lv.door(9, 14, E, NORMAL)
    lv.rect(10, 14, 1, 1)
    lv.door(11, 14, E, ARCHWAY)
    # 6 Well of Souls.
    lv.circle(28, 2, 13)
    lv.column_ring(34.5, 8.5, 5.0, 8)
    lv.door(25, 16, E, NORMAL)
    lv.rect(26, 16, 9, 1)
    lv.door(34, 15, N, ARCHWAY)
    # 7 Library.
    lv.door(41, 8, E, NORMAL)
    lv.rect(42, 8, 1, 1)
    lv.door(43, 8, E, NORMAL)
    lv.rect(44, 4, 14, 11)
    for y in (6, 8, 10, 12):
        lv.column_row(47, 55, y, 1)
    # 8 Observatory Tower.
    lv.door(58, 7, E, NORMAL)
    lv.rect(59, 7, 4, 1)
    lv.door(63, 7, E, ARCHWAY)
    lv.circle(64, 1, 11)
    lv.column_ring(69.5, 6.5, 3.8, 8)
    # 9 Scriptorium.
    lv.door(48, 15, N, NORMAL)
    lv.rect(48, 16, 1, 1)
    lv.door(48, 17, N, NORMAL)
    lv.rect(44, 18, 10, 7)
    # 10 Chapter House.
    lv.door(29, 26, E, ARCHWAY)
    lv.rect(30, 26, 2, 1)
    lv.circle(32, 20, 9)
    lv.door(41, 24, E, NORMAL)
    lv.rect(42, 24, 1, 1)
    lv.door(43, 24, E, NORMAL)
    lv.door(36, 29, S, SECRET)  # bricked-up arch into the main cloister
    lv.rect(36, 30, 1, 1)
    # 11 Ruined Bell Tower.
    lv.door(54, 21, E, NORMAL)
    lv.rect(55, 21, 4, 1)
    lv.door(59, 21, E, ARCHWAY)
    lv.rect(60, 18, 6, 6)
    # 12 Pilgrims' Hall.
    lv.door(66, 21, E, NORMAL)
    lv.rect(67, 21, 2, 1)
    lv.door(69, 21, E, NORMAL)
    lv.rect(70, 20, 14, 10)
    lv.column_row(72, 82, 22)
    lv.column_row(72, 82, 28)
    # 13 Collapsed Gatehouse.
    lv.door(84, 24, E, ARCHWAY)
    lv.rect(85, 22, 8, 6)
    lv.door(93, 24, E, EXIT)
    # 14 Kitchen, reached from the old cloister by the barred door.
    lv.door(24, 43, N, BARRED)
    lv.rect(24, 44, 1, 3)
    lv.door(24, 47, N, NORMAL)
    lv.rect(20, 48, 10, 8)
    # 15 Refectory.
    lv.door(30, 51, E, NORMAL)
    lv.rect(31, 51, 1, 1)
    lv.door(32, 51, E, NORMAL)
    lv.rect(33, 47, 16, 9)
    # 16 Main Cloister (the monks' confinement).
    lv.door(42, 46, N, NORMAL)
    lv.rect(42, 44, 1, 2)
    lv.door(42, 43, N, PORTCULLIS)
    lv.rect(36, 31, 13, 12)
    lv.column_row(38, 47, 33)
    lv.column_row(38, 47, 41)
    # 17 Main Chapel.
    lv.door(49, 40, E, NORMAL)
    lv.rect(50, 40, 2, 1)
    lv.door(52, 40, E, NORMAL)
    lv.door(49, 52, E, NORMAL)
    lv.rect(50, 52, 2, 1)
    lv.door(52, 52, E, NORMAL)
    lv.rect(53, 38, 12, 18)
    lv.column_col(56, 40, 54)
    lv.column_col(62, 40, 54)
    # 18 The Colonnade (south side open to the valley).
    lv.door(65, 54, E, ARCHWAY)
    lv.rect(66, 54, 20, 2)
    lv.column_row(67, 85, 56)
    # 19 Mother Superior's Office.
    lv.door(86, 54, E, NORMAL)
    lv.rect(87, 46, 8, 10)

    lv.note("1", "Servants' Stairhead", 8.5, 40.5)
    lv.note("2", "Old Cloister", 20.5, 34.5)
    lv.note("3", "Mortuary", 7, 29)
    lv.note("4", "Old Dormitory", 5.5, 14.5)
    lv.note("5", "Abandoned Infirmary", 18.5, 17)
    lv.note("6", "Well of Souls", 34.5, 8.5)
    lv.note("7", "Library", 51, 13.5)
    lv.note("8", "Observatory Tower", 69.5, 6.5)
    lv.note("9", "Scriptorium", 49, 21.5)
    lv.note("10", "Chapter House", 36.5, 24.5)
    lv.note("11", "Ruined Bell Tower", 63, 21)
    lv.note("12", "Pilgrims' Hall", 77, 25)
    lv.note("13", "Collapsed Gatehouse", 89, 25)
    lv.note("14", "Kitchen", 25, 52)
    lv.note("15", "Refectory", 41, 51.5)
    lv.note("16", "Main Cloister", 42.5, 37)
    lv.note("17", "Main Chapel", 59, 47)
    lv.note("18", "The Colonnade", 76, 55)
    lv.note("19", "Mother Superior's Office", 91, 51)
    return lv


def main() -> int:
    failed = False
    for lv in (caves(), catacombs(), basement(), monastery()):
        problems = validate(lv)
        for p in problems:
            print(f"{lv.slug}: {p}", file=sys.stderr)
        failed |= bool(problems)
        (OUT / f"{lv.slug}.json").write_text(json.dumps(lv.to_json(), indent=1))
        render(lv, OUT / f"{lv.slug}.png")
        print(f"{lv.slug}: {len(lv.shapes)} shapes, {len(lv.doors)} doors, {len(lv.notes)} notes")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
