"""De Balie, Kleine-Gartmanplantsoen 10, Amsterdam: the former courthouse beside the Leidseplein, a debating centre and theatre.

Brick with stone bands: a long two-storey front on a basement, a stepped-gabled bay at each end, a steep slate roof with a
flat top, and lower halls behind. Architect W.C. Metzelaar, 1892, interior changed in 1987 by Hans Wagner and Rogier
Weijand (youraudiotour.com, the one source reached for this; the building register gives 1936 as the year of the whole).

Measured: the outline (BAG building 0363100012168684) and every height, from the 3DBAG roof faces (2023) and the 0.5 m
AHN surface model: eaves 12.7 m, roof deck 17.3 m, roof box 19.1 m, the hall behind 12 m, the low rear parts 3 to 6.9 m,
above the street (NAP +1.5 m). 3DBAG marks this building's model as less sure, so the rear parts follow the AHN grid.
Estimated: the peaks of the two street gables (18 m, read from a photograph against the eaves).
Seen: the street front from the square and from the south (Panoramax, July 2025) and the PDOK aerial. The rear has
been seen from the air only. The white colonnade south of it belongs to the Max Euweplein and is not drawn, nor are the
dormers, chimneys and gable steps.

Frame: h.site(65.9, 52.36305556, 4.88333333): `along` runs from the back towards the street (east-north-east), `out` runs
south-south-east along the front. The street front is at along -8.8.
"""

LAT, LON, B = 52.36305556, 4.88333333, 65.9
OUTLINE = [(-8.8, -24.0), (-26.7, -23.9), (-26.7, -22.8), (-36.5, -22.7), (-36.5, -21.4), (-51.3, -21.2), (-51.3, -15.6),
           (-47.9, -7.4), (-44.4, -7.3), (-44.3, -3.3), (-40.4, -3.3), (-40.3, 0.7), (-36.3, 0.6), (-36.2, 6.8), (-34.8, 6.8),
           (-34.7, 8.3), (-32.6, 10.3), (-29.7, 10.3), (-27.6, 8.1), (-27.6, 6.6), (-26.5, 6.6), (-26.4, 7.7), (-8.5, 7.5),
           (-8.5, 1.3), (-9.0, 1.3), (-9.2, -17.6), (-8.7, -17.6)]


def draw(h):
    s = h.site(B, LAT, LON)

    def P(ring, base, top, roof=0, shape='', fall=None):
        return [[s.ring(ring)], base, top, roof, shape, None if fall is None else round((B + fall) % 360), 0]

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    E, D = 12.7, 17.3   # eaves and deck of the front building
    a0, a1, o0, o1 = -26.6, -9.0, -23.9, 7.5
    i0, i1, j0, j1 = -21.4, -12.2, -20.8, 4.3
    return {
        'o': [s.ring(OUTLINE)],
        'p': [
            P(box(a0, a1, o0, o1), 0, E),
            P(box(i0, i1, j0, j1), E, D),
            P([(a1, o0), (a1, o1), (i1, j1), (i1, j0)], E, D, D - E, 'skillion', 0),      # roof slope to the street
            P([(a0, o0), (a0, o1), (i0, j1), (i0, j0)], E, D, D - E, 'skillion', 180),    # to the back
            P([(a0, o0), (a1, o0), (i1, j0), (i0, j0)], E, D, D - E, 'skillion', 270),    # to the north
            P([(a0, o1), (a1, o1), (i1, j1), (i0, j1)], E, D, D - E, 'skillion', 90),     # to the south
            P(box(-14.5, -8.7, -24.0, -17.6), 0, 18.0, 5.3, 'gabled', 90),                # north gabled bay
            P(box(-14.5, -8.5, 1.3, 7.5), 0, 18.0, 5.3, 'gabled', 90),                    # south gabled bay
            P(box(-20.3, -17.5, -9.3, -3.5), D, 19.1),                                    # box on the roof
            P(box(-38.7, -26.6, -14.0, -2.5), 0, 11.9, 2.3, 'gabled', 90),                # hall behind
            P(box(-44.5, -26.6, -22.7, -14.0), 0, 6.3, 1.0, 'skillion', 270),             # lean-to north of the hall
            P(box(-44.4, -38.7, -14.0, -3.4), 0, 6.3, 1.0, 'skillion', 180),              # and behind it
            P([(-36.2, -2.5), (-26.6, -2.5), (-26.6, 6.6), (-27.6, 6.6), (-27.6, 8.1), (-29.7, 10.3), (-32.6, 10.3),
               (-34.7, 8.3), (-34.8, 6.8), (-36.2, 6.8)], 0, 5.8),                        # south annex with its bay
            P([(-51.3, -21.2), (-44.5, -21.3), (-44.4, -7.3), (-47.9, -7.4), (-51.3, -15.6)], 0, 2.9),   # low rear rooms
            P([(-44.3, -3.4), (-40.4, -3.3), (-36.2, -3.3), (-36.2, 0.6), (-40.3, 0.7), (-40.4, -3.2)], 0, 3.6),
        ],
        'v': 246,
        'g': [
            '.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####',
        ],
    }
