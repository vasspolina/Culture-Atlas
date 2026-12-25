"""Huis Marseille, Museum for Photography, Keizersgracht 401 and 399, Amsterdam. No. 401 was built about 1665 for
the merchant Isaac Focquier, a classicist sandstone front of three bays with pilasters, a cornice over the third
floor and a raised neck gable of two storeys above it, with a stone in the front showing a plan of Marseille; behind
it the 17th-century plan of front house, court, rear house and garden survives. The museum opened in 1999 and later
took in the brick neighbour no. 399 (three bays, neck gable), to the north. In the garden behind no. 401 stands the
historic garden house (tuinhuis).

Sources: the footprints of the three buildings in the Dutch building register (BAG panden 0363100012172340, no. 401;
0363100012172341, no. 399; 0363100012172338, the garden house), and their heights and roof faces in 3DBAG (LoD 2.2,
release of 3 September 2025), from which the depths where front house, court and rear house meet are read.
OpenStreetMap maps the same outlines (relations 22132951 and 3581187, the museum's building relation 3581185).
Photographs on Wikimedia Commons: no. 401's front from the quay ("Amsterdam Keizersgracht 0401 001"), nos. 397 to
401 along the canal ("Amsterdam - Keizersgracht 399"), and the garden with the garden house.

Published (3DBAG, above the ground, rounded): no. 401 front house eaves 13.7 m and ridge 20.2 m, the middle range over
the court about 14 to 16 m, the rear house eaves about 15 m under a hipped roof to 20.2 m, a low annex at the back
4.4 m; no. 399 front house eaves 13.6 m and ridge 18.1 m, its middle range 13.7 m with a low court roof at 7.2 m and a
15.1 m range behind, the rear house to 16.9 m with its back roof falling to about 11 m; the garden house 4.1 m.
Estimated from the photographs: the neck gables (no. 401: a full-width lower stage to 14.8 m and a neck about 3 m wide
to 20.6 m; no. 399: a neck about 2.6 m wide to 18.6 m). The light wells in the middle ranges are left out.

`along` runs north along the canal front (bearing 3.25) from the south front corner of no. 401; `out` runs east
into the block, away from the water. No. 401 is along 0 to 7.3, no. 399 along 7.3 to 13.1; the garden house stands
at out 47 to 54 behind no. 401.
"""

RING_401 = [(7.2, 29.1), (7.4, 0.0), (0.0, 0.0), (0.2, 30.9), (2.3, 30.9), (2.3, 29.1)]
RING_399 = [(11.1, 29.2), (11.1, 29.7), (10.5, 29.7), (10.5, 31.6), (12.9, 31.7), (13.1, 0.0), (7.4, 0.0),
            (7.1, 31.6), (9.0, 31.6), (9.1, 29.2)]
RING_GARDEN = [(7.0, 50.5), (7.0, 46.8), (6.4, 46.8), (5.5, 48.0), (1.8, 48.1), (0.2, 47.0), (0.3, 54.2)]


def draw(h):
    s = h.site(3.25, 52.3676078, 4.884788)
    part = h.part
    p = []

    # No. 401, Huis Marseille. Front house with its ridge running back from the canal, behind the stone front.
    p.append(part(s.box(0, 7.35, 0.4, 14.8), 0, 20.2, 6.5, 'gabled'))
    # The raised neck gable: a full-width lower stage over the cornice, then the two-storey neck.
    p.append(part(s.box(0.5, 6.8, 0, 0.6), 13.4, 14.8))
    p.append(part(s.box(2.2, 5.1, 0, 0.6), 13.4, 20.6))
    p.append(part(s.box(0, 7.35, 0, 0.4), 0, 13.7))                    # the front wall up to the cornice
    # Middle range round the court, then the rear house under a hipped roof, and the low annex at the back.
    p.append(part(s.box(0, 7.3, 14.8, 19.7), 0, 15.3))
    p.append(part(s.box(0.1, 7.25, 19.7, 29.1), 0, 20.2, 5.2, 'hipped'))
    p.append(part(s.ring([(0.2, 29.1), (2.3, 29.1), (2.3, 30.9), (0.2, 30.9)]), 0, 4.4))

    # No. 399: brick front house with a ridge running back, a neck gable on the canal.
    p.append(part(s.box(7.35, 13.1, 0.3, 13.5), 0, 18.1, 4.5, 'gabled'))
    p.append(part(s.box(7.35, 13.1, 0, 0.3), 0, 13.6))
    p.append(part(s.box(8.95, 11.55, 0, 0.5), 13.4, 18.6))            # the neck gable
    # Middle range: a tall strip on the 401 side, a low court roof, and a range across behind them.
    p.append(part(s.box(7.3, 9.7, 13.5, 17.6), 0, 13.7))
    p.append(part(s.box(9.7, 13.0, 13.5, 17.6), 0, 7.2))
    p.append(part(s.box(7.25, 13.0, 17.6, 20.2), 0, 15.1))
    # Rear house: a short ridge parallel to the canal, then a roof falling back towards the garden.
    p.append(part(s.box(7.2, 13.0, 20.2, 25.8), 0, 16.9, 1.8, 'gabled'))
    p.append(part(s.box(7.15, 12.95, 25.8, 31.6), 0, 16.9, 5.6, 'skillion'))
    p[-1][5] = 93                                                       # falls east, towards the garden

    # The garden house at the end of no. 401's garden.
    p.append(part(s.ring(RING_GARDEN), 0, 4.1))

    o = [s.ring(RING_401), s.ring(RING_399), s.ring(RING_GARDEN)]
    # Its mark: no. 401's stone front, three bays under the cornice, the raised neck gable with the hoist beam.
    mark = ['....###....',
            '...#####...',
            '...#.#.#...',
            '..#######..',
            '.#########.',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '##.##.##.##',
            '##.##.##..#']
    # Seen from across the Keizersgracht: the camera looks east at the fronts.
    return {'o': o, 'p': p, 'v': 93, 'g': mark}
