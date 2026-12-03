#!/usr/bin/env python3
"""Измеритель боксов: сетка с подписями поверх изображения.

Подписи на сетке — абсолютные координаты исходного изображения, поэтому
окно можно вырезать, приблизить и всё равно прочитать координаты без пересчёта.

Примеры:
    measure.py assets/refs/ref01.png
    measure.py assets/refs/ref01.png --crop 120 560 560 700 --zoom 2
    measure.py assets/refs/ref01.png --crop 120 560 560 700 --zoom 2 \
        --boxes work/boxes.json
    measure.py assets/refs/ref01.png --boxes assets/canon/asa_boxes.json \
        --frame ref01_face_panel
"""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

MAJOR = (255, 0, 0, 170)
MINOR = (0, 110, 255, 80)
BOX = (0, 170, 60, 255)
POINT = (255, 0, 255, 255)


def parse():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image")
    ap.add_argument("--crop", nargs=4, type=int, metavar=("X", "Y", "W", "H"))
    ap.add_argument("--zoom", type=int, default=1)
    ap.add_argument("--major", type=int, default=50, help="шаг подписанных линий, px")
    ap.add_argument("--minor", type=int, default=10, help="шаг тонких линий, px")
    ap.add_argument("--boxes", help='JSON: [{"name": ..., "x": .., "y": .., "w": .., "h": ..}] или канон с "boxes"')
    ap.add_argument("--frame", help="имя кадра в каноне, если --boxes указывает на файл с frames")
    ap.add_argument("--out")
    return ap.parse_args()


def main():
    a = parse()
    if a.zoom < 1:
        sys.exit("--zoom должен быть >= 1")

    src = Image.open(a.image).convert("RGB")
    W, H = src.size
    if a.crop:
        x0, y0, w, h = a.crop
        if w <= 0 or h <= 0 or x0 < 0 or y0 < 0 or x0 + w > W or y0 + h > H:
            sys.exit(f"кроп {a.crop} выходит за пределы изображения {W}x{H}")
    else:
        x0, y0, w, h = 0, 0, W, H
    z = a.zoom

    im = src.crop((x0, y0, x0 + w, y0 + h)).resize((w * z, h * z), Image.NEAREST)
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    font = ImageFont.load_default(size=min(12 + 2 * z, 20))

    def label(text, px, py):
        d.rectangle(d.textbbox((px, py), text, font=font), fill=(255, 255, 255, 215))
        d.text((px, py), text, fill=(200, 0, 0, 255), font=font)

    xs = range(-(-x0 // a.minor) * a.minor, x0 + w, a.minor)
    for x in xs:
        px = (x - x0) * z
        major = x % a.major == 0
        d.line([(px, 0), (px, im.size[1])], fill=MAJOR if major else MINOR, width=1)
        if major:
            label(str(x), px + 2, 2)
    ys = range(-(-y0 // a.minor) * a.minor, y0 + h, a.minor)
    for y in ys:
        py = (y - y0) * z
        major = y % a.major == 0
        d.line([(0, py), (im.size[0], py)], fill=MAJOR if major else MINOR, width=1)
        if major:
            label(str(y), 2, py + 2)

    boxes = []
    points = {}
    if a.boxes:
        data = json.loads(Path(a.boxes).read_text())
        if isinstance(data, dict) and "frames" in data:
            if not a.frame or a.frame not in data["frames"]:
                sys.exit(f"укажите --frame из {sorted(data['frames'])}")
            data = data["frames"][a.frame]
        if isinstance(data, dict) and isinstance(data.get("boxes"), dict):
            boxes = [{"name": k, **v} for k, v in data["boxes"].items()]
            points = data.get("points", {})
        else:
            boxes = data
            points = {}
    for b in boxes:
        bx, by, bw, bh = b["x"], b["y"], b["w"], b["h"]
        if not (x0 <= bx and by >= y0 and bx + bw <= x0 + w and by + bh <= y0 + h):
            print(f"предупреждение: бокс {b['name']} вне кропа, не нарисован")
            continue
        p = [(bx - x0) * z, (by - y0) * z, (bx - x0 + bw) * z, (by - y0 + bh) * z]
        d.rectangle(p, outline=BOX, width=max(2, z))
        d.rectangle(d.textbbox((p[0], p[3] + 2), b["name"], font=font), fill=(255, 255, 255, 215))
        d.text((p[0], p[3] + 2), b["name"], fill=BOX, font=font)
    for name, pt in (points or {}).items():
        px, py = (pt["x"] - x0) * z, (pt["y"] - y0) * z
        r = max(3, 2 * z)
        d.line([(px - r, py), (px + r, py)], fill=POINT, width=max(1, z // 2 + 1))
        d.line([(px, py - r), (px, py + r)], fill=POINT, width=max(1, z // 2 + 1))

    out = Path(a.out) if a.out else Path("work/measure") / (
        f"{Path(a.image).stem}_{x0}_{y0}_{w}_{h}_z{z}.png"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB").save(out)

    print(f"image={a.image} size={W}x{H}")
    print(f"crop=({x0}, {y0}, {w}, {h}) zoom={z} grid={a.minor}/{a.major}")
    print(f"out={out}")
    for b in boxes:
        cx, cy = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
        print(f"box {b['name']}: x={b['x']} y={b['y']} w={b['w']} h={b['h']} center=({cx:.1f}, {cy:.1f})")
    for name, pt in (points or {}).items():
        print(f"point {name}: x={pt['x']} y={pt['y']}")


if __name__ == "__main__":
    main()
