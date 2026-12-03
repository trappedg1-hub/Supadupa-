#!/usr/bin/env python3
"""Вклейка с регистрацией: переносит лицо донора на целевое изображение.

Подобное преобразование (масштаб + поворот + перенос) строится по двум парам
регистрационных точек — центрам глаз. Регион донора задаётся боксом; маска —
эллипс с растушёвкой. Тон подгоняется по среднему и СКО внутри маски, с
ограничением усиления, чтобы не перевернуть рисунок.

Пример:
    paste.py --donor assets/refs/asa_ref01_face_panel.jpg \\
        --dbox 226 616 284 333 --dpoints 313,722 461,696 \\
        --target work/gen/asa_p06_full.png --tpoints 402,172 464,172 \\
        --out work/gen/asa_p07.png --report work/gen/asa_p07.json
"""
import argparse
import json
import math
import sys

from PIL import Image, ImageDraw, ImageFilter


def parse_point(s):
    x, y = s.split(",")
    return (float(x), float(y))


def parse():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--donor", required=True)
    ap.add_argument("--dbox", nargs=4, type=int, metavar=("X", "Y", "W", "H"))
    ap.add_argument("--dpoints", nargs=2, required=True, metavar=("X,Y", "X,Y"))
    ap.add_argument("--target", required=True)
    ap.add_argument("--tpoints", nargs=2, required=True, metavar=("X,Y", "X,Y"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--report")
    ap.add_argument("--feather", type=float, default=10.0, help="растушёвка маски, px")
    ap.add_argument("--tone", type=int, default=1, help="1 = подгонять тон, 0 = нет")
    return ap.parse_args()


def similarity(d1, d2, t1, t2):
    """Масштаб, поворот (рад) и коэффициенты обратного аффина для PIL."""
    dv = (d2[0] - d1[0], d2[1] - d1[1])
    tv = (t2[0] - t1[0], t2[1] - t1[1])
    ld = math.hypot(*dv)
    lt = math.hypot(*tv)
    if ld == 0 or lt == 0:
        sys.exit("регистрационные точки совпадают")
    s = lt / ld
    theta = math.atan2(tv[1], tv[0]) - math.atan2(dv[1], dv[0])
    ct, st = math.cos(theta), math.sin(theta)
    a = ct / s
    b = st / s
    c = d1[0] - (a * t1[0] + b * t1[1])
    d = -st / s
    e = ct / s
    f = d1[1] - (d * t1[0] + e * t1[1])
    return s, theta, (a, b, c, d, e, f)


def main():
    args = parse()
    donor = Image.open(args.donor).convert("RGB")
    target = Image.open(args.target).convert("RGB")
    d1, d2 = (parse_point(p) for p in args.dpoints)
    t1, t2 = (parse_point(p) for p in args.tpoints)

    s, theta, aff = similarity(d1, d2, t1, t2)

    # Донор -> холст цели.
    warped = donor.transform(target.size, Image.AFFINE, aff, resample=Image.BICUBIC)

    # Маска: эллипс в боксе донора, перенесённый в координаты цели.
    x, y, w, h = args.dbox
    corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    a, b, c, d, e, f = aff
    # Прямое преобразование: t = s·R·(p − d1) + t1
    ct, st = math.cos(theta), math.sin(theta)
    fwd = []
    for px, py in corners:
        qx = s * (ct * (px - d1[0]) - st * (py - d1[1])) + t1[0]
        qy = s * (st * (px - d1[0]) + ct * (py - d1[1])) + t1[1]
        fwd.append((qx, qy))
    xs = [p[0] for p in fwd]
    ys = [p[1] for p in fwd]
    bx0, bx1 = min(xs), max(xs)
    by0, by1 = min(ys), max(ys)

    mask = Image.new("L", target.size, 0)
    ImageDraw.Draw(mask).ellipse([bx0, by0, bx1, by1], fill=255)
    if args.feather > 0:
        mask = mask.filter(ImageFilter.GaussianBlur(args.feather))

    if args.tone:
        # Подгонка тона внутри маски: среднее и СКО по каждому каналу.
        import numpy as np

        wn = np.asarray(warped, dtype=float)
        tn = np.asarray(target, dtype=float)
        mn = np.asarray(mask, dtype=float) / 255.0
        sel = mn > 0.5
        if sel.any():
            wl = wn[sel].mean(axis=0)
            tl = tn[sel].mean(axis=0)
            ws = wn[sel].std(axis=0) + 1e-6
            ts = tn[sel].std(axis=0) + 1e-6
            gain = np.clip(ts / ws, 0.85, 1.15)
            offset = np.clip(tl - wl * gain, -24, 24)
            wn = wn * gain + offset
            warped = Image.fromarray(
                np.clip(wn, 0, 255).astype("uint8"), "RGB"
            )

    out = target.copy()
    out.paste(warped, (0, 0), mask)
    out.save(args.out)

    # Остаток: куда в точности легли точки.
    def apply(p):
        return (
            s * (ct * (p[0] - d1[0]) - st * (p[1] - d1[1])) + t1[0],
            s * (st * (p[0] - d1[0]) + ct * (p[1] - d1[1])) + t1[1],
        )

    p1, p2 = apply(d1), apply(d2)
    report = {
        "scale": round(s, 4),
        "rotation_deg": round(math.degrees(theta), 2),
        "mask_bbox_target": [round(bx0, 1), round(by0, 1), round(bx1 - bx0, 1), round(by1 - by0, 1)],
        "residual_point1": [round(p1[0] - t1[0], 2), round(p1[1] - t1[1], 2)],
        "residual_point2": [round(p2[0] - t2[0], 2), round(p2[1] - t2[1], 2)],
        "donor": args.donor,
        "target": args.target,
        "out": args.out,
    }
    if args.report:
        with open(args.report, "w") as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
