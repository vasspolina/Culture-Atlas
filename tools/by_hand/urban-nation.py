"""Urban Nation, Bülowstraße 7, Berlin: a corner house of the Gründerzeit rebuilt as a museum by GRAFT (opened 2017): five storeys under low red
roofs, the corner cut off and set slightly forward as a bay, the two museum storeys clad as one plain band with a tall door in the
cut corner. The museum has the two lower storeys; the flats above house the artists of its own residency, Fresh A.I.R.

Measured: outline, Berlin's LoD2 building model (read through basemap.de), which agrees with OpenStreetMap way 33590615 within about 0.3 m;
heights above the pavement, the 1 m surface model of Brandenburg and Berlin (eaves 23.4 m, ridges 26.3); lines of the roof, the 20 cm aerial.
Worked out from a photograph of the corner, scaled by the eaves: top of the clad band 8.2 m, door 7.2 m.
Estimated: how far the band and the roof edge stand out; the depth of the rear wing (the aerial shows its roof about 1.5 m further out than
both outlines). Left out: balconies, windows, murals, roof lights.

`along` runs with Bülowstrasse (bearing 109.2), `out` runs away from it into the block; Zietenstrasse is at the high end of `along`.
"""


def draw(h):
    B = 109.2
    s = h.site(B, 52.4986678, 13.3566505)
    P = []

    def wall(ring, *z):
        P.append(h.part(s.ring(ring), *z))

    def slope(ring, low, high, falls):
        q = h.part(s.ring(ring), low - .3, high, high - low, 'skillion')
        q[5] = falls % 360
        P.append(q)

    back = [(3.9, 19.4), (-10.6, 19.4), (-10.6, 11.9), (-12.3, 10.3), (-14.9, 10.2), (-16.8, 12.1), (-16.8, 12.9), (-23.2, 12.9)]
    # Two museum storeys in one plain skin, open at the tall corner door.
    wall([(-23.2, -4.4), (-4.4, -4.4), (-4.4, -5.1), (2.5, -5.1), (2.95, -4.65), (2.5, -4.2), (3.7, -3), (4.15, -3.45), (4.6, -3), (4.6, 4.1), (4.1, 4.1),
          (4.1, 19.4)] + back[1:], 0, 7.2)
    wall([(-23.2, -4.4), (-4.4, -4.4), (-4.4, -5.1), (2.5, -5.1), (4.6, -3), (4.6, 4.1), (4.1, 4.1), (4.1, 19.4)] + back[1:], 7.2, 8.2)
    wall([(-23.2, -4.2), (-4.2, -4.2), (-4.2, -4.9), (2.4, -4.9), (4.4, -2.9), (4.4, 3.9), (3.9, 3.9)] + back, 8.2, 23.4)
    # Roofs: every plane from the eaves at 23.4 to the ridges at 26.3.
    x = (-3.9, 3.5)
    slope([(-23.2, -4.9), (2.2, -4.9), x, (-23.2, 3.5)], 23.4, 26.3, B - 90)
    slope([(2.2, -4.9), (4.6, -2.5), x], 23.4, 26.3, B - 45)
    slope([(4.6, -2.5), (4.6, 19.4), (-3.9, 19.4), x], 23.4, 26.3, B)
    slope([x, (-3.9, 19.4), (-10.9, 19.4), (-10.9, 10.5)], 23.5, 26.3, B + 180)
    slope([(-23.2, 3.5), x, (-10.9, 10.5), (-16.6, 10.5)], 23.5, 26.3, B + 90)
    slope([(-23.2, 3.5), (-16.6, 10.5), (-16.6, 13.4), (-23.2, 13.4)], 23.5, 26.3, B)
    o = s.ring([(-23.2, -4.4), (-4.4, -4.4), (-4.4, -5.1), (2.5, -5.1), (4.6, -3), (4.6, 4.1), (4.1, 4.1), (4.1, 19.4)] + back[1:])
    return {'o': [o], 'p': P,
            'v': 243,       # across the junction, at the cut corner
            'g': ['...#####...',
                  '.#########.',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#####.#####',
                  '#####.#####',
                  '#####.#####']}
