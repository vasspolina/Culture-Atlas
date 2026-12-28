"""Museum Gallery Alariesto, Jäämerentie 3, Sodankylä: the former municipal hall, a long two-storey plastered house under a hipped
tile roof, with an open porch round its north corner.

Measured, from the National Land Survey of Finland's open laser scan of 2015, in metres above the lawn on the south-west side
(182.1 m above sea): eaves 7.1, ridge 9.65, the porch roof 3.4 at its edge and 4.2 at the wall, the canopy of the second door about 2.6;
also the roof's plan, 28.7 by 12.4 m, which agrees with OpenStreetMap's outline (way 396964245), and the short hips at its ends.
Estimated from photographs (the municipality's, the museum's and the Kauko Sorjonen Foundation's pages): the walls 0.6 m inside the
eaves, the porch floor, its posts and its low corner wall. Not drawn: chimneys, signs, the wooden cladding of the upper storey.

`along` runs south-south-east with the long sides (bearing 151), `out` towards the park; 0, 0 is the middle of the house.
The yard with both doors lies at negative `out`.
"""


def draw(h):
    s = h.site(151, 67.414568, 26.593471)
    a0, a1, w = -14.1, 14.6, 6.2       # the eaves
    r0, r1 = -11.0, 11.6               # the ridge
    eave, top = 7.1, 9.65
    p = [h.part(s.box(a0 + .6, a1 - .6, -w + .6, w - .6), 0, 6.85)]

    def slope(pts, lo, hi, falls):
        return [[s.ring(pts)], lo, hi, round(hi - lo - .25, 2), 'skillion', falls % 360, 0]
    # the roof: two long faces and two short hips, each with a 0.25 m edge
    p.append(slope([(a0, w), (a1, w), (r1, 0), (r0, 0)], 6.85, top, 241))
    p.append(slope([(a0, -w), (a1, -w), (r1, 0), (r0, 0)], 6.85, top, 61))
    p.append(slope([(a0, -w), (a0, w), (r0, 0)], 6.85, top, 331))
    p.append(slope([(a1, -w), (a1, w), (r1, 0)], 6.85, top, 151))
    # the porch round the north corner: floor, corner wall, posts, and a roof falling outwards on both sides
    p.append(h.part(s.ring([(-15.4, -8.0), (-5.2, -8.0), (-5.2, -5.6), (-13.5, -5.6), (-13.5, -2.4), (-15.4, -2.4)]), 0, .5))
    p.append(h.part(s.ring([(-15.4, -8.0), (-12.6, -8.0), (-12.6, -7.7), (-15.1, -7.7), (-15.1, -5.4), (-15.4, -5.4)]), .5, 1.3))
    for a, o in ((-15.2, -7.8), (-12.8, -7.8), (-9.2, -7.8), (-5.5, -7.8), (-15.2, -5.6), (-15.2, -2.7)):
        p.append(h.part(s.box(a - .15, a + .15, o - .15, o + .15), .5, 3.2))
    p.append(slope([(-15.8, -8.4), (-4.9, -8.4), (-4.9, -5.6), (-13.5, -5.6)], 3.15, 4.2, 61))
    p.append(slope([(-15.8, -8.4), (-13.5, -5.6), (-13.5, -2.2), (-15.8, -2.2)], 3.15, 4.2, 331))
    # the canopy over the second door
    p.append([[s.box(9.6, 12.1, -7.2, -5.6)], 2.35, 3.0, .5, 'skillion', 61, 0])
    for a in (9.9, 11.8):
        p.append(h.part(s.box(a - .1, a + .1, -7.0, -6.8), 0, 2.35))
    outline = [s.ring([(-15.8, -8.4), (-4.9, -8.4), (-4.9, -w), (a1, -w), (a1, w), (a0, w), (a0, -2.2), (-15.8, -2.2)])]
    mark = ['..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '#####.#.#..',
            '#.#.#####..',
            '#.#.#.#.#..',
            '#.#.#####..']
    return {'o': outline, 'p': p, 'v': 200, 'g': mark}
