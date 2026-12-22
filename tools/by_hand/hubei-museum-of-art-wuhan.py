"""Hubei Museum of Art, Wuhan (opened 2007 to 2008, on Huangli Road beside the Hubei Provincial Museum, East Lake).

A large stone-clad block, flat-topped and almost windowless, with a deep glazed recess high on its west front at the
north end, and in front of it a semicircular hall: a ring of slender columns around a glass wall, two storeys high,
with a roof terrace and a balustrade, and above the terrace a lower drum faced in stone with a cracked pattern.

OpenStreetMap maps the whole building as one outline (way 363656367, named 湖北美术馆) without heights: a block about
117 m by 27 m, its long side running north-north-east, with the segment of a circle (radius about 46 m) bulging west
from it. The outline agrees with the three Wikimedia Commons photographs seen (20230208 Hubei Museum of Art.jpg from
the north-west, HUBEI MUSEUME OF ART.JPG and Hubei-Museum-of-Art-0142.jpg from the west across the forecourt), which
show the colonnade ending some 20 m short of the block's north end, as in the outline, so it is kept as it is.

Published (maigoo encyclopedia entry): four storeys above ground and one below, 25,000 m2; galleries 4.8 m clear on
the ground floor, 3.8 m on the second and third. No height and no architect found. Estimates, scaled off the
photographs: the block about 24 m (some two and a half times the colonnade), the colonnade and its terrace 10 m with
the balustrade to 11 m, the stone drum on the terrace to 14 m, its radius some 12 m inside the columns; the glass wall
about 4 m behind the columns.

`along` runs with the block's west front, from south-south-west to north-north-east (bearing 18.8); `out` runs east,
into the block, so the semicircular hall lies at negative `out`. The frame is at the record's pin, which stands on
the building.
"""
import math


def draw(h):
    s = h.site(18.8)
    part = h.part
    p = []

    CA, CO, R = -4.2, -6.5, 46.3   # the circle the west front follows
    CHORD = -3.5                   # the block's west face, where the hall meets it

    def segment(r):
        """The part of a circle of radius r in front of the block (out < CHORD)."""
        t = math.degrees(math.asin((CHORD - CO) / r))
        pts = []
        n = 40
        for i in range(n + 1):
            a = math.radians(180 - t + (180 + 2 * t) * i / n)
            pts.append((CA + r * math.cos(a), CO + r * math.sin(a)))
        return s.ring(pts)

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The block: 117 m by 27 m, 24 m high, flat top.
    box(-54.4, 62.9, CHORD, 23.2, 0, 24.0)
    # The low wing at its south-west corner, as mapped.
    box(-60.3, -47.0, -16.9, CHORD, 0, 10.0)
    # The semicircular hall: the glass wall behind the columns, the terrace slab over the columns, its balustrade.
    p.append(part(segment(R - 4.0), 0, 9.3))
    p.append(part(segment(R), 9.3, 10.0))
    tb = math.degrees(math.asin((CHORD - CO) / R))
    p.append(part(s.arc(CA, CO, R - 0.6, R - 0.2, 180 - tb, 360 + tb, 40), 10.0, 11.0))
    # The stone drum standing on the terrace.
    p.append(part(segment(R - 12.0), 10.0, 14.0))
    # The columns of the ring.
    n = 24
    t = math.degrees(math.asin((CHORD - CO) / (R - 0.8)))
    for i in range(n):
        a = math.radians(180 - t + 3 + (180 + 2 * t - 6) * i / (n - 1))
        x, y = CA + (R - 0.8) * math.cos(a), CO + (R - 0.8) * math.sin(a)
        box(x - 0.45, x + 0.45, y - 0.45, y + 0.45, 0, 9.3)

    return {
        'o': [OUTLINE(s)],
        'p': p,
        # From the forecourt to the west, looking east-south-east at the colonnade and the block behind it.
        'v': 110,
        'g': [
            '....#######',
            '....#######',
            '....#######',
            '....###..##',
            '.#########.',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }


def OUTLINE(s):
    """The outline as OpenStreetMap maps it (way 363656367), in the frame."""
    pts = [(-47.2, -16.8), (-46.1, -22.9), (-44.2, -29.2), (-41.1, -35.7), (-37.3, -41.0), (-32.6, -44.4),
           (-26.7, -47.2), (-17.8, -49.9), (-7.1, -51.4), (0.8, -51.2), (7.5, -50.2), (14.5, -48.1), (22.8, -44.3),
           (28.8, -39.7), (34.2, -33.8), (39.2, -24.0), (40.7, -16.9), (40.7, -3.5), (62.8, -3.5), (62.9, 23.2),
           (-54.4, 23.2), (-54.4, -6.8), (-60.3, -6.8), (-60.2, -16.9)]
    return s.ring(pts)
