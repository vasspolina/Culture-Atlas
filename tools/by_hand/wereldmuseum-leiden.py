"""Wereldmuseum Leiden (until 2023 Museum Volkenkunde), Steenstraat 1, Leiden.

The museum has stood since 1937 in the former Academisch Ziekenhuis, the university hospital built around 1870-1873
(BAG year of construction 1870) at the edge of the old town between the Morssingel and the Steenstraat. It is one
brick range of three storeys under slate mansard roofs with dormers: a long front range facing north-north-west over
the Morssingel side, a projecting pavilion with a low porch at its middle and a pavilion at each end, and three wings
running back south-south-east from it (the long west wing, a centre wing and a short east block). Visitors arrive from
the Steenstraat across the forecourt on the east, where the east block carries the WERELDMUSEUM lettering.

Sources: nl.wikipedia (history, 1937 move); OpenStreetMap way 287747847 (ref:bag 0546100000044109) for the footprint,
which is right and is used as the outline; the 3D BAG (api.3dbag.nl, pand 0546100000044109) for the heights, measured
by laser over the ground (maaiveld 0.35 m NAP): ridges of the front range and the wings at 19.8-20 m, mansard breaks
at about 17.5 m on the front range and 14.5 m on the pavilions, the porch and the west annex at 6.6 m, stair bays at
about 18 m. A Wikimedia Commons photograph (Wereldmuseum Leiden, October 2025) for the east block from the forecourt.
Roof forms are simplified to mansards and gables; the split of the parts is estimated from the 3D BAG roof faces.

Frame: `along` runs with the front range at bearing 77 degrees (east-north-east), from the west end (along -58) to the
east end on the forecourt (along 51.5); `out` runs south-south-east, from the porch on the front (out -18) to the end
of the west wing (out 56). Origin at the pin, which lies in the front range by the centre pavilion. The camera looks
west-south-west at the east block from the Steenstraat forecourt.
"""

OUTLINE = [(1.5, -16.3), (1.5, -13.4), (7.4, -13.5), (7.3, -7.6), (36.7, -7.8), (36.7, -11.8), (51.4, -11.9),
           (51.5, 8.1), (50.5, 8.1), (50.6, 15.8), (51.5, 15.8), (51.6, 25.2), (36.9, 25.2), (36.8, 8.2), (7.6, 8.2),
           (7.6, 29.8), (11.6, 29.8), (11.6, 35.5), (7.7, 35.6), (7.7, 38.8), (6.6, 39.9), (-6.6, 40.0),
           (-7.8, 38.9), (-7.8, 35.7), (-11.6, 35.7), (-11.7, 30.0), (-7.8, 29.9), (-7.9, 8.3), (-40.7, 8.5),
           (-40.7, 10.8), (-38.6, 10.8), (-38.6, 14.4), (-40.6, 14.4), (-40.6, 16.5), (-38.5, 16.5), (-38.5, 22.1),
           (-35.8, 22.0), (-35.8, 30.9), (-39.8, 30.9), (-39.8, 35.9), (-35.8, 35.9), (-35.7, 54.5), (-50.3, 54.7),
           (-50.6, 56.3), (-52.5, 56.5), (-53.5, 55.5), (-53.6, 54.0), (-51.7, 52.9), (-51.8, 35.6), (-53.7, 35.6),
           (-53.7, 39.0), (-58.3, 39.0), (-58.4, 28.1), (-53.7, 28.1), (-53.7, 31.5), (-51.8, 31.4), (-51.9, 16.6),
           (-50.9, 16.6), (-50.9, 8.4), (-52.0, 8.4), (-52.1, -6.6), (-54.5, -6.6), (-54.6, -19.4), (-37.2, -19.3),
           (-37.2, -10.8), (-37.4, -10.8), (-37.4, -7.2), (-8.1, -7.5), (-8.1, -13.3), (-2.3, -13.3), (-2.3, -18.3),
           (1.5, -18.3)]


def draw(h):
    s = h.site(77)
    P = h.part
    b = s.box
    parts = [
        # long front range, walls to the mansard break, low upper roof to a ridge at 19.8 m
        P(b(-37.4, 36.7, -7.5, 8.3), 0, 19.8, 3, 'hipped'),
        # centre pavilion projecting to the front, mansard roof
        P(b(-8.1, 7.4, -13.4, 8.3), 0, 19.7, 5.2, 'mansard'),
        # low entrance porch in front of it
        P(b(-2.3, 1.5, -18.3, -13.4), 0, 6.6),
        # centre wing running back, ridge down its length
        P(b(-7.9, 7.6, 8.3, 40), 0, 19.8, 3, 'gabled'),
        # stair bays either side of the centre wing
        P(b(-11.7, 11.6, 29.8, 35.7), 0, 17.9, 3.4, 'mansard'),
        # east block on the forecourt (the lettered front)
        P(b(36.7, 51.5, -11.9, 25.2), 0, 20, 5.5, 'mansard'),
        P(b(50.4, 51.5, 8.1, 15.8), 0, 14.5),
        # west end pavilion projecting to the front
        P(b(-54.6, -37.2, -19.4, -6.6), 0, 20, 5.5, 'mansard'),
        # long west wing running back
        P(b(-52, -35.8, -6.6, 54.6), 0, 19.9, 5.4, 'mansard'),
        # stair bays on the inner side of the west wing
        P(b(-40.7, -35.8, 8.5, 22), 0, 18, 3.5, 'mansard'),
        P(b(-39.8, -35.8, 30.9, 35.9), 0, 18, 3.5, 'mansard'),
        # one-storey annex on the outer side of the west wing
        P(b(-58.4, -51.8, 28.1, 39), 0, 6.6),
        # small turret at the far corner of the west wing
        P(s.circle(-51.9, 54.9, 1.9, 12), 0, 12.7),
    ]
    return {
        'o': [s.ring(OUTLINE)],
        'p': parts,
        'v': 257,
        'g': [
            '...........',
            '..#..#..#..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
