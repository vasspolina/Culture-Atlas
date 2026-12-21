"""Museo de la Revolución Democrática y Cultural, Orinoca, Oruro (opened 3 February 2017; no architect is published).

The museum is three blocks named after Orinoca's three ayllus, set round a paved ceremonial plaza that opens north:
Inchura (the puma: a basement and three storeys, about 2,043 m2), Sullca (the llama, about 1,897 m2) and Collana (the
armadillo, two storeys, about 1,596 m2), 10,814 m2 in all (Spanish Wikipedia; Los Tiempos). Those floor areas and
storey counts are published; every height and plan size here is estimated.

Sources: Bing aerial imagery of the site (the plan of each block), and photographs of the plaza front (Los Tiempos,
June 2023 and February 2017; RPP, December 2019): to the west a crescent of dark brown overlapping shells, the
armadillo's back, ending at the plaza in a glazed rotunda under a dark hood; in the middle the beige entrance block
with the Inti mask, a sloping red roof behind it and a taller orange tower behind that; to the east a beige
four-storey block with a glazed corner. Behind, to the south, the long Sullca block with a white faceted roof, its
north end rounded. Heights are counted from storeys and from the photographs (about 4 m a storey): the shells about
11 m, the entrance block 12 m, the east block 16 m, the orange tower 19 m.

OpenStreetMap's outline (way 548172102) has the south and east blocks roughly but leaves out most of the crescent, so
the outline is drawn here from the imagery. The record's pin lies about 180 m north, in the village; the building is
round -18.96885, -67.25794. `along` runs east and `out` runs south, from that point.
"""
import math


def draw(h):
    s = h.site(90, -18.96885, -67.25794)
    part = h.part

    def en(pts):          # (east, north) metres to a ring
        return s.ring([(e, -n) for e, n in pts])

    p = []
    # Collana: the armadillo's back, a crescent of four shells round the west of the plaza, each with a curved top,
    # stepping down a little toward the south; the glazed rotunda under its hood at the north end.
    ca, co = -14.0, -10.0          # the crescent's middle, in along/out
    for (d0, d1), top in (((-262, -232), 10.0), ((-232, -202), 11.0), ((-202, -172), 11.5), ((-172, -146), 11.0)):
        p.append(part(s.arc(ca, co, 14.0, 27.0, d0, d1, 10), 0, top, 3.0, 'round'))
    p.append(part(s.circle(-30.0, -27.0, 6.5, 24), 0, 9.5, 2.5, 'cone'))
    # The orange tower behind the entrance, its flat top above everything.
    p.append(part(en([(-24, 0), (-11, 0), (-11, 18), (-24, 18)]), 0, 19.0))
    # The entrance block on the plaza, where the Inti mask stands, and the red roof that slopes up behind it and bends
    # south between the blocks.
    p.append(part(en([(-11, 12), (12, 12), (12, 22), (-11, 22)]), 0, 12.0))
    p.append(part(en([(-11, 0), (8, 0), (8, 12), (-11, 12)]), 0, 10.0, 2.0, 'skillion'))
    p.append(part(en([(4, -16), (14, -16), (14, 2), (4, 2)]), 0, 10.0, 2.0, 'hipped'))
    # Inchura: the east block, a long four-storey prism set on the diagonal, its glazed corner to the plaza.
    p.append(part(en([(12, 19), (42, -20), (37, -26), (16, -26), (14, -6), (8, 10)]), 0, 16.0, 3.0, 'hipped'))
    # Sullca: the south block, long north to south, its north end rounded, under the white faceted roof.
    south = [(7, -38), (-19, -38), (-15, -9)]
    for i in range(9):                           # the rounded north end
        t = math.radians(180 - 180 * i / 8)
        south.append((-4 + 11 * math.cos(t), -9 + 6 * math.sin(t)))
    p.append(part(en(south), 0, 15.0, 3.5, 'hipped'))

    o = en([(-30, 36), (-15, 24), (10, 23), (14, 20), (42, -20), (37, -26), (16, -26), (7, -38), (-19, -38),
            (-17, -26), (-22, -15), (-33, -9), (-41, 2), (-41, 14), (-38, 26)])
    # Its mark: the plaza front, the tall east block, the tower over the entrance and the mask, the shells to the west.
    mark = ['...........',
            '.....##....',
            '.##..##....',
            '.##.####.##',
            '.##.#.###.#',
            '.##.#.##.##',
            '###########']
    # The plaza front faces north: the camera looks south across the plaza.
    return {'o': [o], 'p': p, 'v': 190, 'g': mark}
