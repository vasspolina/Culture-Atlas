"""Kumsusan Palace of the Sun, Pyongyang (built 1976 as the Kumsusan Assembly Hall; a mausoleum since 1995).

From photographs taken across the square and the moat, all from the north and north-east (Wikimedia Commons:
"General view of Kumsusan Memorial Palace.jpg", "Kumsusan Memorial Palace, Pyongyang.jpg", "Kumsusan Memorial Palace in
Pyongyang.jpg", "North Korea - Kumsusan (5015230319).jpg", "Kumsusan Palace of the Sun - Panorama.jpg"), and the
footprint OpenStreetMap maps. The plan is OpenStreetMap's: the outline, the 42 m square of the middle block, the two
wings beside it and the round-ended hall to the west are its rings, re-measured in metres. No height is published.
OpenStreetMap tags 35 m on the middle block, 25 m on the wings and 20 to 25 m on the west hall; the heights here are
estimates read from the photographs against the flagpoles and the people on the square, close to those tags: the
middle block's cornice at 31 m, the set-back storey above it to 38 m, its cap to 40 m, the wings 26 m, the west hall
17 and 23 m, the low colonnaded front and the entrance pavilion 10 to 15 m. The rear wing and the east block were
not seen in any photograph: their plan is mapped, their heights (14 and 12 m) are guesses. The long covered corridor
from the tram stop is not drawn.

`along` runs east-north-east with the front, `out` runs away from the square, into the building (the front faces
north-north-west, at negative `out`); the origin is the middle of the central block.
"""
import math


def draw(h):
    s = h.site(78.15, 39.063408, 125.788925)
    part = h.part
    p = []

    def slab(a0, a1, o0, o1, base, top, over=0.0, lip=1.5):
        """A block with a flat cornice that stands out `over` metres on every side."""
        if over:
            p.append(part(s.box(a0, a1, o0, o1), base, top - lip))
            p.append(part(s.box(a0 - over, a1 + over, o0 - over, o1 + over), top - lip, top))
        else:
            p.append(part(s.box(a0, a1, o0, o1), base, top))

    def round_end(a0, a1, o_front, o_back):
        """A hall whose front (negative out) end is a half circle."""
        r, ca = (a1 - a0) / 2, (a0 + a1) / 2
        pts = [(ca + r * math.cos(math.radians(t)), o_front + r * math.sin(math.radians(t))) for t in range(180, 361, 10)]
        return s.ring(pts + [(a1, o_back), (a0, o_back)])

    # The low front: the entrance pavilion out on the square under its wide canopy, the neck behind it with a second
    # canopy under the portrait, and the colonnaded ranges to either side.
    slab(-38.5, 40, -64.5, -46, 0, 10.5, 2.5)
    slab(-18.5, 18, -46, -21, 0, 12)
    slab(-27, 27, -36, -19, 0, 15, 2.0)
    slab(27, 64.4, -21, -13, 0, 11, 1.5)
    slab(64.4, 82, -27, -13, 0, 11, 1.5)
    slab(82, 112.3, -17, 32, 0, 12, 1.0)
    slab(-62.2, -27, -20.6, -13, 0, 11, 1.5)
    slab(-80.2, -62.2, -24.8, -13, 0, 11, 1.5)
    slab(-97.8, -62.2, -6, 49, 0, 12)
    slab(-129.3, -97.8, -10.8, 49.5, 0, 12, 1.0)
    slab(-145.8, -129, 31.7, 49.5, 0, 12)
    # The wings: two tall storeys of arched windows over the base, under a deep cornice.
    slab(21, 62, -15, 37, 0, 26, 2.0, 2.0)
    slab(-63, -21, -15, 35, 0, 26, 2.0, 2.0)
    slab(-21, 23, 21, 46, 0, 25)
    # The middle block: a 42 m square with the portrait on its front, a deep cornice, a set-back storey with its own
    # cornice, and a cap.
    slab(-21, 21, -21, 21, 0, 31, 3.0, 2.0)
    slab(-16, 16, -16, 16, 31, 38, 2.5, 1.5)
    slab(-14.5, 14.5, -14.5, 14.5, 38, 40, 1.5, 1.0)
    # Behind: the rear wing and the east block (plan mapped, heights guessed).
    slab(-24.6, 31.2, 46, 121, 0, 14)
    slab(48.6, 142.2, 31.7, 69.3, 0, 12)
    slab(48.6, 112.3, 37, 47, 0, 12)
    # The west hall: round-ended towards the square, in two tiers, each with a cornice; a terrace in front, side
    # ranges and two feet at the back.
    slab(-216, -164.3, -51.8, -30, 0, 5)
    slab(-233.4, -146, -39.3, 76, 0, 5)
    slab(-232, -146, -13, 74, 0, 15)
    p.append(part(round_end(-221, -159, -14, 74), 0, 15.5))
    p.append(part(round_end(-223, -157, -14, 76), 15.5, 17))
    p.append(part(round_end(-213, -166, -14, 60), 17, 21.5))
    p.append(part(round_end(-215, -164, -14, 62), 21.5, 23))
    slab(-219, -207, 60, 81.6, 0, 17)
    slab(-172, -159.5, 60, 81.6, 0, 17)
    # The ground the palace covers, as OpenStreetMap outlines it.
    outline = [(-128.8, 49.4), (-145.6, 49.7), (-145.5, 73.5), (-159.5, 73.7), (-159.5, 81.4), (-219.1, 81.8),
               (-219.2, 76.1), (-233.1, 76.1), (-233.7, -39.2), (-216.0, -39.4), (-216.0, -51.7), (-164.3, -52.0),
               (-164.2, -41.2), (-146.2, -41.2), (-145.7, 31.9), (-129.0, 31.5), (-129.5, -10.6), (-97.8, -11.0),
               (-97.8, -6.0), (-80.1, -6.1), (-80.4, -24.7), (-62.2, -25.0), (-62.2, -20.4), (-26.6, -20.8),
               (-26.8, -35.6), (-18.5, -35.7), (-18.6, -45.3), (-38.4, -45.0), (-38.7, -63.9), (39.8, -64.8),
               (40.1, -46.8), (18.1, -46.5), (18.1, -36.3), (26.9, -36.4), (27.1, -20.9), (64.4, -21.4), (64.4, -27.2),
               (81.9, -27.4), (82.0, -16.6), (112.0, -17.0), (112.6, 31.8), (142.0, 31.5), (142.4, 68.7), (48.7, 69.9),
               (48.5, 46.9), (30.7, 47.2), (31.7, 120.6), (-24.1, 121.3), (-25.1, 45.7), (-53.6, 46.1), (-53.5, 55.9),
               (-78.9, 56.2), (-79.0, 48.8)]
    # Its mark: the stepped middle block with the portrait, between the wings, over the colonnade.
    mark = ['...#####...',
            '....###....',
            '..#######..',
            '...#####...',
            '###########',
            '.####.####.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the square, as in every photograph: the camera looks south-south-east at the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 168, 'g': mark}
