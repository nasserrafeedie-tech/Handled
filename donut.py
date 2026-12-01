#!/usr/bin/env python3
"""Spinning ASCII donut. Run: python3 donut.py  (Ctrl+C to quit)
Pass --frames N to render N frames and exit."""
import math
import sys
import time

W, H = 80, 40
SHADES = ".,-~:;=!*#$@"


def frame(A, B):
    out = [" "] * (W * H)
    zbuf = [0.0] * (W * H)
    sA, cA, sB, cB = math.sin(A), math.cos(A), math.sin(B), math.cos(B)
    theta = 0.0
    while theta < 6.28:
        ct, st = math.cos(theta), math.sin(theta)
        phi = 0.0
        while phi < 6.28:
            sp, cp = math.sin(phi), math.cos(phi)
            cx, cy = cp + 2, ct * 0 + st  # circle point, offset from axis
            cy = st
            cx = 2 + ct
            d = 1 / (sp * cx * sA + cy * cA + 5)
            t = sp * cx * cA - cy * sA
            x = int(W / 2 + 30 * d * (cp * cx * cB - t * sB))
            y = int(H / 2 + 15 * d * (cp * cx * sB + t * cB))
            n = int(8 * ((cy * sA - sp * ct * cA) * cB
                         - sp * ct * sA - cy * cA - cp * ct * sB))
            o = x + W * y
            if 0 <= y < H and 0 <= x < W and d > zbuf[o]:
                zbuf[o] = d
                out[o] = SHADES[max(0, min(n, len(SHADES) - 1))]
            phi += 0.02
        theta += 0.07
    return "\n".join("".join(out[i:i + W]) for i in range(0, W * H, W))


def main():
    frames = int(sys.argv[sys.argv.index("--frames") + 1]) if "--frames" in sys.argv else None
    A = B = 0.0
    i = 0
    try:
        while frames is None or i < frames:
            sys.stdout.write("\x1b[H\x1b[2J" if frames is None else "")
            print(frame(A, B))
            A += 0.07
            B += 0.03
            i += 1
            if frames is None:
                time.sleep(0.03)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
