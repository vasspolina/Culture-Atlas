"""Museo Casa Moneta, Base Orcadas, Laurie Island, South Orkney Islands: the prefabricated wooden house of 1905, brought from
Buenos Aires on the corvette Uruguay (the Argentine Navy's page on the museum): one low black house under a pitched roof,
with a small canopy on two posts at its door.

OpenStreetMap maps the base's houses without names. The museum is taken to be its black house of 13.1 by 5.5 m
(way 360745970): the Navy's photograph of the front shows a red gabled house close behind its right end, which is where
the red gabled way 360745971 stands from this one, and an oblique photograph shows the hills on the matching side. The other
black house of the base is 37 m long and 7.8 m deep, too large. The outline is OpenStreetMap's.

Heights are estimates, scaled from the door in the Navy's photograph of the front and from a photograph of the south end:
walls 2.4 m, ridge 3.9 m. The canopy, the door side and the concrete footing are seen in the same photographs.

along runs north-north-west, the length of the house; out runs to the front.
"""


def draw(h):
    s = h.site(343.6, -60.737732, -44.737523)
    part = h.part
    A, O = 6.35, 2.65
    p = [
        part(s.box(-A - 0.5, A + 0.3, -O - 0.3, O + 0.6), 0, 0.12),
        part(s.box(-A, A, -O, O), 0, 2.4),
        # The roof, a little beyond the walls.
        [[s.box(-A - 0.25, A + 0.25, -O - 0.25, O + 0.25)], 2.3, 3.9, 1.5, 'gabled', 73.6, 0],
        # The canopy at the door, on two posts, left of the middle.
        [[s.box(-2.2, -0.5, O, O + 1.1)], 2.2, 2.45, 0.2, 'skillion', 73.6, 0],
        part(s.box(-2.15, -2.05, O + 0.95, O + 1.05), 0, 2.2),
        part(s.box(-0.65, -0.55, O + 0.95, O + 1.05), 0, 2.2),
    ]
    mark = ['.#########.',
            '###########',
            '###########',
            '#.#..#.#.##',
            '#.#..#.#.##',
            '###..######']
    return {'o': [s.box(-A, A, -O, O)], 'p': p, 'v': 254, 'g': mark}
