"""Stift Admont, the Benedictine abbey with its library and museum: the three long ranges round the garden court, the
neo-Gothic church in the west range with its two spires, and the lower range on the south-west.

After the fire of 1865 Wilhelm Buecher rebuilt the church (consecrated 1869). Plan: OpenStreetMap's outline. Heights are
measured from Austria's open lidar (BEV, surface model, 1 m cells, 15 Sept 2024; ground 639 to 641 m): ranges 19.7 m to
the eaves and 23 m to the ridge, corner pavilions 26 m, nave ridge 28 m, aisles 14 m, south-west range 16 m. The abbey
gives its spires as 73 and 74 m. Their storeys (parapet 37 m, gables 47 m) are scaled from the abbey's aerial photograph
taken from the south-east, and the church front is checked against a photograph from the west. Estimated: the width of the
pediment on the east front, the roof of the choir. Left out: buttresses, pinnacles, the garden pavilion and the chapel by
the pond.
`along` runs east-north-east (bearing 77.7, the axis of the church), `out` runs south-south-east down the east front.
"""
import math


def draw(h):
    s = h.site(77.7, 47.57502, 14.46216)
    b, part, ring = s.box, h.part, s.ring

    def cross(r, base, top, roof):
        q = part(r, base, top, roof, 'gabled')
        q[6] = 1
        return q

    p = [
        # The east range (188 m), the north and south ranges, the arm at the south-west corner.
        part(b(68.4, 85.5, -93.8, 94.2), 0, 19.7),
        part(b(68.4, 85.5, -78.0, 78.0), 19.7, 22.9, 3.2, 'gabled'),
        part(b(-13.8, 68.4, -93.8, -76.7), 0, 19.0),
        part(b(-1.0, 68.4, -93.8, -76.7), 19.0, 22.6, 3.6, 'gabled'),
        part(b(-14.4, 68.4, 77.8, 94.0), 0, 19.0),
        part(b(-1.5, 68.4, 77.8, 94.0), 19.0, 22.8, 3.8, 'gabled'),
        part(b(-14.2, -1.9, 68.0, 80.0), 0, 19.4),
        part(b(-14.2, -1.9, 68.0, 80.0), 19.4, 22.8, 3.4, 'hipped'),
        # The west range on both sides of the church.
        part(b(-13.8, -0.9, -76.7, -52.1), 0, 19.6),
        part(b(-13.8, -0.9, -78.0, -44.0), 19.6, 23.3, 3.7, 'gabled'),
        part(b(-13.8, -0.7, -37.0, -15.4), 0, 19.6),
        part(b(-13.8, -0.7, -41.0, -15.4), 19.6, 23.2, 3.6, 'gabled'),
        # The four corner pavilions.
        part(b(68.0, 86.0, -94.2, -76.0), 0, 21.2),
        part(b(68.0, 86.0, -94.2, -76.0), 21.2, 25.6, 4.4, 'pyramidal'),
        part(b(68.0, 86.0, 77.4, 94.6), 0, 21.2),
        part(b(68.0, 86.0, 77.4, 94.6), 21.2, 26.0, 4.8, 'pyramidal'),
        part(b(-16.9, -0.6, -94.0, -76.5), 0, 21.2),
        part(b(-16.9, -0.6, -94.0, -76.5), 21.2, 25.2, 4.0, 'pyramidal'),
        part(b(-14.8, -0.2, 78.4, 94.4), 0, 21.2),
        part(b(-14.8, -0.2, 78.4, 94.4), 21.2, 25.6, 4.4, 'pyramidal'),
        # The pediment in the middle of the east front, and the glass lift tower at its south end.
        cross(b(75.0, 86.2, -11.0, 11.0), 19.7, 23.4, 3.7),
        part(b(85.5, 90.0, 79.0, 83.0), 0, 18.5),
        part(s.circle(91.4, 81.1, 2.5, 16), 0, 19.4),
        # The church: aisles, the chapels at their west end, the nave and the choir.
        part(b(-51.0, -13.8, -55.3, -28.4), 0, 12.0),
        part(b(-51.0, -13.8, -52.5, -46.5), 12.0, 14.3),
        part(b(-51.0, -13.8, -37.3, -31.2), 12.0, 14.3),
        part(s.circle(-42.9, -57.0, 4.6, 8), 0, 13.6),
        part(s.circle(-42.9, -27.0, 4.6, 8), 0, 13.6),
        part(b(-58.5, 5.0, -46.8, -37.0), 0, 20.5),
        part(b(-58.5, 5.0, -47.2, -36.6), 20.5, 28.6, 8.1, 'gabled'),
        part(ring([(4.0, -47.0), (7.5, -47.0), (11.3, -44.0), (11.3, -40.0), (7.5, -37.0), (4.0, -37.0)]), 0, 20.5),
        part(ring([(3.0, -47.2), (7.7, -47.2), (11.5, -44.0), (11.5, -39.9), (7.7, -36.7), (3.0, -36.7)]), 20.5, 28.2, 7.7, 'hipped'),
        # The west gable between the towers.
        cross(b(-60.3, -57.5, -46.0, -37.2), 20.5, 32.0, 11.5),
    ]
    # The towers: square to the parapet, then eight-sided behind their gables, then the spire.
    for co, top in ((-49.8, 74.0), (-33.4, 73.0)):
        ca = -55.6
        p.append(part(b(ca - 4.6, ca + 4.6, co - 4.1, co + 4.1), 0, 28.0))
        p.append(part(b(ca - 4.3, ca + 4.3, co - 3.9, co + 3.9), 28.0, 37.3))
        p.append(part(b(ca - 3.5, ca + 3.5, co - 3.5, co + 3.5), 37.3, 47.5, 5.5, 'pyramidal'))
        octagon = s.ring([(ca + 3.2 * math.cos(math.radians(22.5 + 45 * i)), co + 3.2 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])
        p.append(part(octagon, 40.0, 67.0, 24.0, 'pyramidal'))
        p.append(part(s.circle(ca, co, 0.45, 8), 64.0, top))
        p.append(part(s.circle(ca, co, 1.1, 8), 67.5, 68.8))
    # The lower range on the south-west, in an angle, with the glazed cellar restaurant in its corner.
    p += [
        part(b(-83.4, -69.0, -10.6, 64.0), 0, 11.8),
        part(b(-83.4, -69.0, -10.6, 64.0), 11.8, 16.3, 4.5, 'hipped'),
        part(b(-83.4, -33.0, 52.0, 64.4), 0, 11.8),
        part(b(-83.4, -33.0, 52.0, 64.4), 11.8, 17.0, 5.2, 'hipped'),
        part(b(-48.0, -33.0, 52.4, 85.4), 0, 11.8),
        part(b(-48.0, -33.0, 52.4, 85.4), 11.8, 16.4, 4.6, 'hipped'),
        part(ring([(-48.0, 64.4), (-55.0, 64.4), (-55.0, 68.0), (-57.6, 72.1), (-58.3, 75.0), (-57.8, 78.3), (-55.1, 82.6), (-48.0, 82.6)]), 0, 4.5),
    ]
    west = ring([(-60.2, -53.8), (-51.0, -53.8), (-46.3, -55.2), (-45.5, -61.5), (-40.6, -61.5), (-38.5, -55.3), (-13.8, -55.3), (-13.8, -76.6), (-16.9, -76.6), (-16.9, -93.9), (85.4, -93.9), (85.6, 78.8),
                 (91.3, 78.5), (93.7, 79.3), (94.0, 81.3), (93.0, 82.8), (85.8, 83.4), (85.7, 94.2), (-14.4, 93.8), (-14.0, 68.0), (-1.9, 68.0), (-2.0, 77.8), (68.4, 77.6), (68.4, -76.6), (-1.1, -76.7),
                 (-0.9, -47.2), (7.4, -47.1), (11.4, -44.0), (11.4, -40.0), (7.4, -37.0), (-0.7, -37.0), (-0.6, -15.4), (-13.7, -15.3), (-13.7, -28.3), (-38.5, -28.3), (-40.6, -22.8), (-45.5, -22.8),
                 (-46.3, -29.3), (-60.1, -29.3)])
    southwest = ring([(-84.4, 63.5), (-82.4, -10.8), (-68.1, -10.4), (-69.8, 51.8), (-32.3, 52.8), (-33.3, 85.6), (-48.2, 86.0), (-48.2, 82.6), (-55.1, 82.6), (-58.3, 75.0), (-55.0, 68.0), (-55.0, 64.3)])
    # The long east front with its pediment, the twin spires behind it.
    mark = ['.....#.#...',
            '.....#.#...',
            '....##.##..',
            '....#####..',
            '#.....#...#',
            '##...###.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [west, southwest], 'p': p, 'v': 298, 'g': mark}
