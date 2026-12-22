"""Le 19, Centre régional d'art contemporain, 19 avenue des Alliés, Montbéliard (founded 1993, opened 1995).

The record is an association, a regional contemporary art centre. By the organisation rule it is drawn as the building it
occupies: a 1920s industrial hall that the centre's own site and the d.c.a. network call the warehouse of Peugeot's
first offices, ceded to the city in 2009. No source seen calls it a dairy. It stands opposite Montbéliard station,
set back from the avenue behind a paved forecourt, with the ibis Styles hotel against its north side.

Sources: OpenStreetMap's museum node "Le 19" (6307794843, addr. 19 avenue des Alliés) lies inside cadastral building
way 81964339, a near-parallelogram about 27 m (east-north-east) by 20 m; its ring is the outline here. The Esri World
Imagery aerial shows one pitched roof whose ridge runs east-north-east with a long skylight strip on each slope, and
a separately tiled patch at the east end. Photographs seen: the centre's own front view (le19crac.com, "le-19-crac")
showing the east front as a flat-topped screen of horizontal timber slats, the sign "Centre régional d'art
contemporain" on a dark band at its south end, a black-framed glazed box cantilevered from it right of centre, and
the white hotel rising a little higher beside it; two gallery views (montagnes-du-jura.fr) showing a single hall under
timber rafters on steel tie trusses with skylights near the ridge and a tall white end wall with high windows.
Published: 1920s date, 550 m2 of exhibition space. Estimated: every height (eaves 7 m, ridge 11 m, front screen 9 m,
from the hotel's three storeys beside it and the gallery views) and the depth of the front block (5 m).

Frame: h.site(334) at the museum's south-east corner: `along` runs north-north-west along the front on the avenue,
`out` runs east-north-east (towards the avenue); the hall lies at negative `out`.
"""

RING = [(6.8003533, 47.510606), (6.800029, 47.5104964), (6.8000236, 47.5104942), (6.8000331, 47.5104893),
        (6.8001048, 47.5104449), (6.8001278, 47.5104307), (6.8001853, 47.5103952), (6.8002162, 47.5103762),
        (6.8002628, 47.510391), (6.8005233, 47.5104771), (6.8005405, 47.5104814), (6.8004925, 47.5105468),
        (6.8004799, 47.5105646), (6.8004268, 47.5106345), (6.8003533, 47.510606)]


def draw(h):
    s = h.site(334, 47.5104814, 6.8005405)
    P = h.part
    o = [[list(p) for p in RING]]
    # corners of the near-parallelogram in (along, out)
    se = s.of([6.8005405, 47.5104814])     # south-east (front, south end)
    ne = s.of([6.8004268, 47.5106345])     # north-east (front, north end, at the hotel)
    nw = s.of([6.8000236, 47.5104942])     # west end, north
    sw = s.of([6.8002628, 47.510391])      # west end, south

    def q(f0, f1, t0=0.0, t1=1.0):
        """A piece of the quad: f runs from the back (0) to the front (1), t from south (0) to north (1)."""
        def pt(f, t):
            back = (sw[0] + (nw[0] - sw[0]) * t, sw[1] + (nw[1] - sw[1]) * t)
            front = (se[0] + (ne[0] - se[0]) * t, se[1] + (ne[1] - se[1]) * t)
            return (back[0] + (front[0] - back[0]) * f, back[1] + (front[1] - back[1]) * f)
        return s.ring([pt(f0, t0), pt(f1, t0), pt(f1, t1), pt(f0, t1)])

    hall = P(q(0.0, 0.83), 0, 11, 4, 'gabled')
    hall[5] = 154            # the slopes fall north-north-west and south-south-east: ridge runs east-north-east
    parts = [
        hall,
        # the front block behind the timber-slat screen on the forecourt, flat-topped
        P(q(0.81, 1.0), 0, 9),
        # the dark sign band at the south end of the front
        P(q(0.99, 1.02, 0.0, 0.12), 0, 9),
        # the glazed box cantilevered from the screen, right of centre as seen from the avenue
        P(s.box(ne[0] * 0.42, ne[0] * 0.80, ne[1] * 0.5 - 0.5, ne[1] * 0.5 + 1.6), 4, 7.6),
    ]
    g = ['...........',
         '...........',
         '##########.',
         '#.#########',
         '#.#.......#',
         '#.#.......#',
         '#.#########',
         '#.########.',
         '#.########.',
         '#.########.',
         '###########']
    return {'o': o, 'p': parts, 'v': 244, 'g': g}
