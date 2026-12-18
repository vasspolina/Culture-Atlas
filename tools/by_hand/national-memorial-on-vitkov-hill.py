"""National Memorial on Vitkov Hill, Prague (Jan Zazvorka, 1929 to 1933, finished 1938; Zizka statue Bohumil Kafka, 1950).

A long granite block on the ridge of Vitkov, set east-north-east along the hill. The tall hall stands at its west end,
facing the city. In front of it a terrace with two flights of steps, and on a round pedestal before them the
equestrian statue of Jan Zizka.
Published (Czech Wikipedia, National Museum): 143 m long including the statue pedestal, 27.6 m wide, 31.5 m high;
statue 9 m high and 9.6 m long. Plan from OpenStreetMap (ways 454893470 to 454893474 and the pedestal wall 816538057).
Its pieces measure 107.5 m from the west face to the round east end, plus 34.7 m of terrace and pedestal: 142.2 m. The
surrounding block measures 27.8 m across. Both agree with the published figures.
The heights of the tall hall (31.5) and the pilastered side block (18) are OpenStreetMap's. The rest are estimates from
photographs on Wikimedia Commons: the west front from the plaza, seen head-on and from the south-west; the south side
and round east end from the south-east; the east end from the fountain; and an aerial image. The low parts beside the
hall's west end are about 13 m. The terrace and pedestal are about 6 m above the plaza. The east wing's first section
is 10 m with a glazed clerestory, and its round end is 13 m. OpenStreetMap gives the whole east wing 5 m (layer 1),
which the photographs do not support. The statue is a few blocks: pedestal, horse, rider.
`along` runs east-north-east (bearing 76.1) from the hall's west end as OpenStreetMap maps it, at 50.088467, 14.449551. `out`
runs square to it, toward the south-south-east. The hall lies between along -6
and 50 and between out -8.2 and 8.2.
"""
import math


def draw(h):
    s = h.site(76.1, 50.088467, 14.449551)
    part = h.part
    p = []

    # The round east end: a half circle on the end of the east wing.
    def stadium(a0, a1, o0, o1, n=12):
        r, oc = (o1 - o0) / 2, (o0 + o1) / 2
        pts = [(a0, o0), (a1, o0)]
        pts += [(a1 + r * math.sin(math.pi * i / n), oc - r * math.cos(math.pi * i / n)) for i in range(1, n)]
        pts += [(a1, o1), (a0, o1)]
        return s.ring(pts)

    # The tall hall, 31.5 m (OSM). Its flat west face rises straight from the terrace, flush with the low wings'
    # pilastered west face at along -6 (OSM draws the hall from along 0, but the photographs show no step in front).
    p.append(part(s.box(-6.0, 49.9, -8.2, 8.2), 0, 31.5))
    # The low wings either side of its west end, about 13 m.
    p.append(part(s.box(-6.0, 16.0, -12.3, -8.2), 0, 13.0))
    p.append(part(s.box(-6.0, 16.0, 8.2, 13.7), 0, 13.0))
    # The side block with its rows of pilasters, around the hall's east part, 18 m (OSM).
    p.append(part(s.box(16.0, 63.4, -13.2, 14.5), 0, 18.0))
    # East wing: a 10 m first section with a glazed clerestory, then the round end, about 13 m.
    p.append(part(s.box(63.4, 84.2, -7.0, 8.0), 0, 10.0))
    p.append(part(s.box(63.4, 84.2, -4.0, 5.0), 10.0, 12.5))
    p.append(part(stadium(84.2, 94.0, -6.6, 7.9), 0, 13.0))
    # A canopy on the south side, over the terrace there.
    p.append(part(s.box(48.6, 58.3, 14.5, 27.2), 0, 6.0))

    # The west terrace before the hall, and the steps up to it on either side of the pedestal.
    p.append(part(s.box(-27.9, -6.0, -11.6, 13.5), 0, 6.0))
    for o0, o1 in ((-11.6, -4.7), (7.3, 13.5)):
        for a0, top in ((-34.4, 2.0), (-32.2, 4.0), (-30.0, 5.5)):
            p.append(part(s.box(a0, -27.9, o0, o1), 0, top))
    # The round pedestal in front of the steps (OSM wall 816538057), with the Czech lion on its face.
    pedestal = ([(-20.8, -4.7), (-34.2, -4.7)]
                + [(-34.2 - 6.0 * math.sin(math.pi * i / 12), 1.3 - 6.0 * math.cos(math.pi * i / 12)) for i in range(1, 12)]
                + [(-34.2, 7.3), (-20.8, 7.3)])
    p.append(part(s.ring(pedestal), 0, 6.0))
    # The statue: its block pedestal, the horse, its neck and head, and the rider. The rider faces west, over the city.
    p.append(part(s.box(-37.0, -29.0, -1.0, 3.6), 6.0, 11.5))
    p.append(part(s.box(-36.0, -28.5, 0.2, 2.4), 11.5, 16.5))
    p.append(part(s.box(-37.6, -35.0, 0.5, 2.1), 15.0, 18.5))
    p.append(part(s.box(-33.4, -30.6, 0.3, 2.3), 16.5, 20.5))

    outline = [s.ring([(-6.0, -12.3), (16.0, -12.3), (16.0, -13.2), (63.4, -13.2), (63.4, -7.0), (94.0, -6.6)]
                      + [(94.0 + 7.25 * math.sin(math.pi * i / 12), 0.65 - 7.25 * math.cos(math.pi * i / 12)) for i in range(1, 12)]
                      + [(94.0, 7.9), (63.4, 8.2), (63.4, 14.5), (16.0, 14.5), (16.0, 13.7), (-6.0, 13.7)])]
    # Its mark: the west front. The tall slab with the rider against it, the low wings, the terrace with its two
    # flights of steps, and the round pedestal.
    mark = ['...#####...',
            '...##.##...',
            '...#...#...',
            '.###.#.###.',
            '.###...###.',
            '.#########.',
            '###########',
            '##.#####.##',
            '#..#####..#',
            '...#####...']
    # Seen from the plaza west of the statue, a little from the south, so the south side's pilasters show too.
    return {'o': outline, 'p': p, 'v': 66, 'g': mark}
