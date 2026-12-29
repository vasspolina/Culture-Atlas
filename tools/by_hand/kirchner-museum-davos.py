"""Kirchner Museum Davos, Promenade 82 (Annette Gigon and Mike Guyer, 1992): four glass-clad halls, each a plain box with a glazed lantern storey under
a flat roof, standing apart in a low flat-roofed foyer that runs between them. The door is under a canopy cut into the foyer's corner.

Measured: plan and every roof height, from swisstopo's lidar surface (2020), above the pavement of the Promenade (1552.1 m above sea): halls 9.0 m,
foyer 4.2, entrance ramp 0.4. OpenStreetMap's outline agrees. Architects and the year 1992 from OpenStreetMap and the federal register of buildings.
Estimated from photographs: how deep the porch is cut in (2.8 m) and the thickness of its canopy. The ground falls away behind: there the walls stand
on a concrete base that reaches 2 to 4 m below the street, which is not drawn.

`along` runs south-west with the Promenade (bearing 242.3), `out` north-west, towards the street.
"""


def draw(h):
    s = h.site(242.3, 46.80010, 9.82662)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # the four halls
    box(-37.3, -26.7, -6, 13.2, 9)
    box(-23.5, -2.9, 2.6, 13.2, 9)
    box(-20.7, .1, -11.2, -1, 9)
    box(3.1, 13.6, -17.8, -4.6, 9)
    # the foyer between them
    p.append(h.part(s.ring([(-26.7, -5.8), (-20.7, -5.8), (-20.7, -1), (.1, -1), (.1, -5.8), (3.1, -5.8), (3.1, -4.6), (13.6, -4.6), (13.6, 6.4),
                            (7.2, 6.4), (7.2, 9.2), (-2.9, 9.2), (-2.9, 2.6), (-23.5, 2.6), (-23.5, 13.1), (-26.7, 13.1)]), 0, 4.2))
    # the porch and its ramp
    box(7.2, 13.6, 6.4, 9.2, 4.2, 3.7)
    box(7.2, 13.6, 6.4, 16.6, .4)
    o = [(-37.3, -6), (-20.7, -6), (-20.7, -11.2), (.1, -11.2), (.1, -5.8), (3.1, -5.8), (3.1, -17.8), (13.6, -17.8), (13.6, 9.2), (-2.9, 9.2),
         (-2.9, 13.2), (-37.3, 13.2)]
    # From the Promenade, looking at the door past the front hall.
    return {'o': [s.ring(o)], 'p': p, 'v': 125,
            'g': ['######.....',
                  '#.#.#..####',
                  '######.#.##',
                  '######.####',
                  '###########',
                  '#######.#.#',
                  '#######.#.#',
                  '###########']}
