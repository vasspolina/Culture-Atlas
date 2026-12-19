"""teamLab Borderless (MORI Building DIGITAL ART MUSEUM), in the basement of Garden Plaza B, Azabudai Hills, Toranomon
5-9-1, Tokyo (Mori Building with Yamashita Sekkei; low-rise buildings and landscape by Heatherwick Studio; built by
Obayashi, completed June 2023). The museum moved here from Odaiba and opened on 9 February 2024; it fills the lower
floors, so what stands above the ground is Garden Plaza B itself.

Garden Plaza B is the low-rise building on the corner of Sakurada-dori, opposite Kamiyacho. Its front on Sakurada-dori
is the one it is known from: granite ribs that cross like woven ribbons over a glass front, with a tall glass block of
eight storeys at its south end; the front to the north, towards Garden Plaza A, is a row of glass arches stepping down.
From behind these fronts a planted roof with a glazed strip and curved, stepped parapets falls westwards towards
the Central Green. Sources: OpenStreetMap (way 1228802256, "Garden Plaza B", outline only, no height); Wikimedia
Commons photographs "At Tokyo 2024 550.jpg" and "Azabudai Hills (Garden Plaza B, towers, and sign; 2025-11-06).jpg"
(the Sakurada-dori front, from the east), "Azabudai Hills Garden Plaza A and B 20241021 (II)" and "(III)" (the corner
and the arched north front), "Official opening of Azabudai Hills 22.jpg" (the planted roof falling to the west),
"January 2024, Azabudai Hills 4.jpg" (the entrance); the Bulgari store list (Garden Plaza B 1F, Toranomon 5-9-1).

Published: eight storeys above ground and three below (property listings); the outline (OpenStreetMap). Estimated
from the photographs: the tall glass block at 38 m, the ribbed front at 30 m stepping to 24 m at the north tip, and
the planted roof falling in steps from 26 m to 10 m at its west end. No aerial view was seen, so the steps of the roof
are drawn as the side views show them, not measured.

`along` runs east (bearing 90) from the pin, `out` runs south. The Sakurada-dori front runs from along 24, out 32 to
the north-east tip at along 42, out -9; the north front runs back from the tip to along 0, out -27; the west end of
the building is at along -72. The pin stands on the building, near the middle of its north front.
"""

STEPS = [(-80, -55, 10.0), (-55, -40, 14.0), (-40, -25, 18.0), (-25, -12, 22.0), (-12, 0, 26.0)]


def clip(poly, keep):
    """Sutherland-Hodgman: the part of a polygon (list of (a, o)) on the side where keep(p) >= 0 (keep is linear)."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = keep(p), keep(q)
        if fp >= 0:
            out.append(p)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out


def band(poly, a0, a1, o0=-999, o1=999):
    for f in (lambda p: p[0] - a0, lambda p: a1 - p[0], lambda p: p[1] - o0, lambda p: o1 - p[1]):
        poly = clip(poly, f)
    return [(round(a, 2), round(o, 2)) for a, o in poly]


def draw(h):
    s = h.site(90, 35.662, 139.74342)
    part = h.part
    mapped = [
        [139.743399, 35.6618213], [139.7433951, 35.6618154], [139.7435088, 35.6617754], [139.7436868, 35.6617128],
        [139.7437536, 35.6618385], [139.7438808, 35.6620779], [139.7434177, 35.6622403], [139.7433972, 35.6622016],
        [139.7432466, 35.6622543], [139.7432203, 35.6622047], [139.7429412, 35.6623023], [139.7429218, 35.6622657],
        [139.7428719, 35.6622831], [139.7428532, 35.6622478], [139.7427541, 35.6622824], [139.7427291, 35.6622351],
        [139.7427077, 35.6622425], [139.7426276, 35.6622383], [139.7426431, 35.6620453], [139.7426671, 35.6620443],
        [139.7426942, 35.662048], [139.7431635, 35.6619108], [139.7431593, 35.6618991], [139.743399, 35.6618213]]
    foot = [s.of(p) for p in mapped[:-1]]
    p = []
    # The planted roof falling westwards to the Central Green, in steps.
    for a0, a1, top in STEPS:
        p.append(part(s.ring(band(foot, a0, a1)), 0, top))
    # The east part behind the two fronts: the ribbed front at 30 m, stepping to 24 m at the north-east tip.
    p.append(part(s.ring(band(foot, 0, 26, -999, 14)), 0, 30.0))
    p.append(part(s.ring(band(foot, 26, 50, -999, 14)), 0, 24.0))
    # The tall glass block of eight storeys at the south end of the Sakurada-dori front.
    p.append(part(s.ring(band(foot, 0, 50, 14, 999)), 0, 38.0))
    # The glazed strip along the planted roof, a low ridge on the steps.
    for a0, a1, top in STEPS[1:]:
        p.append(part(s.box(a0 + 1, a1 - 1, -22, -16), top, top + 1.2))
    return {
        'o': [mapped],
        'p': p,
        'v': 255,
        'g': [
            '##.........',
            '##.#.#.#...',
            '###.#.#.#..',
            '##.#.#.#.#.',
            '###.#.#.#.#',
            '##.#.#.#.#.',
            '###.#.#.#.#',
            '##.#.#.#.#.',
            '###.#.#.#.#',
            '##.#.#.#.#.',
            '###########',
        ],
    }
