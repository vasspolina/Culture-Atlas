"""The Armoury Chamber of the Moscow Kremlin Museums, inside the Kremlin's west wall beside the Borovitskaya Gate
(Konstantin Thon, 1844 to 1851): a long three-storey palace range that bends to follow the street, white and yellow
between tall carved columns, under a green metal roof with yellow chimneys, with a half-octagon standing out of its back
towards the wall. Only the Armoury Chamber: the museums' cathedrals and palaces on Cathedral Square, the Kremlin wall
and its towers, and the lower range joined on to the north (the Commandant's side) are not drawn.

Sources: OpenStreetMap relation 1359335 (the outline) and the parts 3427806 (walls) and 3427807 to 3427932 (each face of
the roof, with its height and fall), which are taken over; Esri aerial picture (the same faces, the bend, the
half-octagon); Wikimedia Commons photographs "Kremlin Armoury building, 2014-10-04.jpg" and "MoscowKremlin Armoury
S30.jpg" (the street front), "Borovitskaya Tower and Kremlin Armory.jpg" (from the north-east) and "Moscow - 6-2026 -
Armory.jpg" (the south-west end over the Kremlin wall).

Measured: the plan. The heights are the mapped ones (walls 22 m, ridge 27.5 m, half-octagon 30 m); people on the
pavement in the photographs give about 20 to 24 m for the walls, so they are kept. Estimated: the chimneys. The street
falls to the south-west; the model stands on one level.

Points are (metres east, metres north) of the pin.
"""

WALLS = [(-33.1, -24.0), (-33.2, -24.5), (-33.6, -28.5), (-31.0, -31.3), (-30.7, -31.7), (-27.1, -35.7), (-25.4, -35.6),
        (-21.2, -35.2), (-20.0, -36.4), (-18.4, -34.9), (-15.9, -32.7), (22.7, 2.0), (28.6, 7.3), (29.1, 9.0),
        (35.5, 31.6), (27.4, 29.9), (21.5, 35.6), (17.1, 36.9), (8.5, 39.3), (4.6, 25.9), (11.4, 24.1), (12.5,
        21.5), (-4.4, 6.4), (-11.3, 7.5), (-17.3, 2.1), (-17.0, -5.0), (-28.4, -15.2), (-32.6, -18.9), (-34.3,
        -20.3), (-32.9, -22.0)]

# Faces of the roof: (top, rise, bearing the face falls towards, plan).
ROOF = [
    (27.5, 5.5, 138, [(-22.4, -24.8), (-9.6, -13.4), (3.8, -1.4), (17.3, 10.6), (28.6, 7.3), (22.7, 2.0), (-15.9, -32.7), (-18.4, -34.9)]),
    (27.5, 5.5, 106, [(21.6, 17.4), (24.5, 27.5), (35.5, 31.6), (29.1, 9.0), (28.6, 7.3)]),
    (27.5, 5.5, 16, [(35.5, 31.6), (24.5, 27.5), (14.1, 30.4), (8.5, 39.3), (17.1, 36.9), (21.5, 35.6), (27.4, 29.9)]),
    (27.5, 5.5, 286.5, [(14.1, 30.4), (8.5, 39.3), (4.6, 25.9)]),
    (27.5, 5.5, 194.4, [(4.6, 25.9), (14.1, 30.4), (24.5, 27.5), (11.4, 24.1)]),
    (27.5, 5.5, 246.3, [(11.4, 24.1), (12.5, 21.5), (24.5, 27.5)]),
    (27.5, 5.5, 286, [(21.6, 17.4), (24.5, 27.5), (12.5, 21.5)]),
    (27.5, 5.5, 318, [(3.8, -1.4), (17.3, 10.6), (12.5, 21.5), (-4.4, 6.4)]),
    (27.5, 5.5, 318, [(-22.4, -24.8), (-9.6, -13.4), (-17.0, -5.0), (-28.4, -15.2), (-32.6, -18.9)]),
    (27.5, 5.5, 275.5, [(-32.9, -22.0), (-33.1, -24.0), (-33.2, -24.5), (-33.6, -28.5), (-22.4, -24.8), (-32.6, -18.9)]),
    (27.5, 5.5, 228.2, [(-33.6, -28.5), (-31.0, -31.3), (-30.7, -31.7), (-27.1, -35.7), (-22.4, -24.8)]),
    (27.5, 5.5, 174.6, [(-18.4, -34.9), (-22.4, -24.8), (-27.1, -35.7), (-25.4, -35.6), (-21.2, -35.2)]),
    (27.5, 5.5, 293.8, [(21.6, 17.4), (12.5, 21.5), (20.5, 15.0)]),
    (27.5, 5.5, 302.7, [(12.5, 21.5), (20.5, 15.0), (19.1, 12.8)]),
    (27.5, 5.5, 122.7, [(20.5, 15.0), (28.6, 7.3), (19.1, 12.8)]),
    (27.5, 5.5, 113.8, [(28.6, 7.3), (21.6, 17.4), (20.5, 15.0)]),
    (27.5, 5.5, 130.7, [(28.6, 7.3), (17.3, 10.6), (19.1, 12.8)]),
    (27.5, 5.5, 310.7, [(19.1, 12.8), (12.5, 21.5), (17.3, 10.6)]),
    (30, 8, 267.8, [(-6.7, -3.2), (-17.0, -5.0), (-17.3, 2.1)]),
    (30, 8, 317.6, [(-6.7, -3.2), (-17.3, 2.1), (-11.3, 7.5)]),
    (30, 8, 9.3, [(-11.3, 7.5), (-6.7, -3.2), (-4.4, 6.4)]),
    (30, 8, 9.3, [(-4.4, 6.4), (3.8, -1.4), (-6.7, -3.2)]),
    (30, 8, 267.8, [(-6.7, -3.2), (-17.0, -5.0), (-9.6, -13.4)]),
    (30, 2.5, 138.6, [(-6.7, -3.2), (-9.6, -13.4), (3.8, -1.4)]),
]
CHIMNEYS = [(-23.0, -29.0), (-14.5, -21.5), (-1.5, -10.0), (7.5, -2.0), (22.0, 10.5), (27.5, 20.5)]


def draw(h):
    s = h.site(90)
    R = lambda pts: s.ring([(e, -n) for e, n in pts])
    p = [h.part(R(WALLS), 0, 22)]
    for top, rise, fall, pts in ROOF:
        p.append([[R(pts)], round(top - rise, 2), top, rise, 'skillion', fall, 0])
    for e, n in CHIMNEYS:
        p.append(h.part(s.box(e - 0.7, e + 0.7, -n - 0.7, -n + 0.7), 23, 27.8))
    return {
        'o': [R(WALLS)],
        'p': p,
        'v': 330,   # looking north-north-west: the long street front and its bend
        'g': [
            '..#..#..#..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
