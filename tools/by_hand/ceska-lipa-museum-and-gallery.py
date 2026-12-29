"""Vlastivedne muzeum a galerie, Ceska Lipa: the former Augustinian monastery, founded in 1627 by Albrecht of Wallenstein.

Drawn: the four-winged monastery round its court, with the short wing toward the garden, and beside it the cloister walk
(ambit) round the Loreto house (1698), with the block of the Holy Stairs (1725) and the chapel of the Holy Trinity
(1762-66). The museum's own site (muzeumcl.cz) names all of these as its rooms and gives the dates. The basilica of All
Saints with its tower, which closes the fourth side of the court, is a parish church and is left out.
Plan: OpenStreetMap's outlines, which fit the state aerial. Measured, from the Czech state surface model (CUZK, 0.5 m,
from aerial pictures, so soft at the edges), above the garden: ridges of the four wings 15.4 to 16.1, eaves about 10.2, garden wing 10.4,
ambit 7.5, Loreto house 10.7, Holy Stairs 15, chapel 16.9. The ground inside the ambit lies about 1.5 m higher and is drawn level
with the rest. Eaves and the pitch of the small roofs are read from the same model and photographs (mistopisy.cz, vyletnik.cz,
kudyznudy.cz). Pilasters, the eyebrow windows, the arches of the ambit and the small roof lanterns are left out.
`along` runs with the garden front toward the church (east-north-east), `out` toward the garden.
"""
import math


def draw(h):
    B = 73.7
    s = h.site(B, 50.6858333, 14.5344444)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    def plane(pts, base, top, drop, a, o):
        """A sloping roof piece: `top` at its high side, falling by `drop` toward (a, o)."""
        q = h.part(s.ring(pts), base, top, drop, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # The monastery: walls of the west, north, south and court-side ranges, then the roofs, mitred at the two free corners.
    E, T = 10.2, 15.8
    box(-21.3, -5.4, -27.5, 15, 0, E)
    box(-5.4, 17.3, -27.5, -15.7, 0, E)
    box(-5.4, 17.3, 3.5, 15, 0, E)
    nw, sw = (-13.5, -21.7), (-13.5, 9.3)
    for pts, a, o in (([(-21.6, -27.8), nw, sw, (-21.6, 15.3)], -1, 0), ([nw, sw, (-5.4, 3.5), (-5.4, -15.7)], 1, 0),
                      ([(-21.6, -27.8), (17.3, -27.8), (17.3, -21.7), nw], 0, -1), ([nw, (17.3, -21.7), (17.3, -15.7), (-5.4, -15.7)], 0, 1),
                      ([(-21.6, 15.3), (17.3, 15.3), (17.3, 9.3), sw], 0, 1), ([sw, (17.3, 9.3), (17.3, 3.5), (-5.4, 3.5)], 0, -1)):
        plane(pts, E, T, T - E, a, o)
    plane([(13.6, -15.7), (17.3, -15.7), (17.3, 3.5), (13.6, 3.5)], 0, 12.6, 2.6, -1, 0)
    # The garden range going on beside the church, the wing into the garden, the link to the ambit along the street.
    plane([(17.3, 8.8), (33.5, 8.8), (33.5, 15.2), (17.3, 15.2)], 0, 13.6, 3.4, 0, 1)
    box(13, 18.2, 13, 27.9, 0, 10.4, 1.6, 'hipped')
    box(-33.1, -21.3, -27.5, -21, 0, 11.4, 1.8, 'gabled')
    # The cloister walk: street, court-side, garden and far ranges, with the lean-tos outside them.
    e, t = 5.4, 7.5
    for a0, a1, o0, o1 in ((-75.5, -31.6, -24, -19), (-36.7, -31.6, -21.5, 10.7), (-75.6, -28, 8.1, 13.4), (-70.6, -65.7, -21.5, 10.7)):
        box(a0, a1, o0, o1, 0, t, t - e, 'gabled')
    plane([(-31.6, -21), (-27.2, -21), (-27.2, -7.5), (-31.6, -7.5)], 0, 4.8, 1, 1, 0)
    plane([(-44.5, 13.4), (-29, 13.4), (-29, 16.6), (-44.5, 16.6)], 0, 5.4, 1.9, 0, 1)
    plane([(-75.5, 1), (-70.6, 1), (-70.6, 8.1), (-75.5, 8.1)], 0, 6.6, 2.8, -1, 0)
    # The Loreto house in the court, the Holy Stairs.
    box(-54.3, -48.1, -12, .5, 0, 10.7, 2.8, 'hipped')
    box(-56.6, -45.4, 6, 26.2, 0, 15.1, 4.7, 'hipped')
    # The chapel of the Holy Trinity: rounded corners, and a roof with one plane to each side.
    c = [(-83.3, -8.2), (-79.3, -11.2), (-71.3, -11.2), (-65.7, -6.9), (-65.7, -1.4), (-71.3, .8), (-79.3, .8), (-83.3, -2.8)]
    add(c, 0, 11.8)
    r0, r1 = (-77.8, -5.2), (-71.8, -5.2)
    for i in range(8):
        a, b = c[i], c[(i + 1) % 8]
        top = [r0] if i in (0, 6, 7) else [r1] if i in (2, 3, 4) else [r1, r0] if i == 1 else [r0, r1]
        plane([a, b] + top, 11.8, 16.9, 5.1, b[1] - a[1], a[0] - b[0])
    o = [s.ring([(-75.5, -24), (-33.1, -24), (-33.1, -27.6), (17.3, -27.6), (17.3, 8.8), (33.5, 8.8), (33.5, 15.2), (18.2, 15.2), (18.2, 27.9),
                 (13, 27.9), (13, 15.2), (-21.3, 15.2), (-21.3, -20.9), (-27.2, -20.9), (-27.2, -7.5), (-28, -7.5), (-28, 16.6),
                 (-45.4, 16.6), (-45.4, 26.2), (-56.6, 26.2), (-56.6, 13.4), (-75.6, 13.4), (-75.6, 1), (-79.3, .8), (-83.3, -2.8),
                 (-83.3, -8.2), (-79.3, -11.2), (-70.6, -11.2), (-70.6, -19), (-75.5, -19)])]
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the garden, the Holy Stairs on the left and the long front on the right.
    return {'o': o, 'p': p, 'v': 5, 'g': mark}
