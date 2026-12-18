"""National Museum, Lagos, Awolowo Road, Onikan, Lagos Island (Ministry of Public Works, Wikidata; built 1956, opened 1957).

The record's building is the one OpenStreetMap maps as the multipolygon relation 10307824 (building, tourism=museum)
inside the grounds named "National Museum" (way 671991295, Wikidata Q1311732): a ring of wings round a courtyard. Its
outline fits the Esri aerial view closely and is kept here as it is, courtyard included. OpenStreetMap gives no height.

Massing from the photographs on Wikimedia Commons ("Lagos-National-Museum-Front-IMG 6520cut.png", "National Museum
Lagos viewing from front.jpg", "National Museum Lagos-Viewing from the front.jpg", "National Museum, Lagos.jpg",
"Garden in front of museum (6349971557).jpg", "National Museum-Around The Premises View from the right.jpg") and the
aerial view. The front is a long two-storey gallery wing facing south-west over the garden, gently curved (concave to
the garden: its facade fits a circle of 79.2 m radius whose centre lies 102 m west and 42 m south of the pin), with a
glazed upper storey between pilasters and a shallow gabled roof that ends in a gable to the south-east. A one-storey
block faced in stone stands in front of that end and wraps round it. Behind, round the courtyard: a one-storey wing to
the north-west, a large hall to the north-east and a block to the south-east.

Published: only the date. Estimated from the photographs (air-conditioner units and people for scale): the front wing's
eaves at 8 m (ground storey 4.2 m), its ridge at 9.7 m, the stone block 4.5 m; the rear wings' heights are guesses
from the aerial view and one photograph of the courtyard (a one-storey verandah wing meeting a two-storey wing).
Frames: `s` is north (along) and east (out) of the pin, so arcs about the curve's centre take compass degrees; `t`
runs along the courtyard's north-east side from its north corner towards the south-east (`along`), with `out` pointing
into the courtyard, so the rear wings lie at negative out.
"""

OUTER = [[3.4031388, 6.4445688], [3.4032022, 6.4446388], [3.4031897, 6.4446501], [3.4032818, 6.4447551],
         [3.4033563, 6.4446993], [3.4034664, 6.4448393], [3.4035191, 6.4448046], [3.4035454, 6.4448398],
         [3.4036178, 6.4447922], [3.4035875, 6.4447529], [3.4036284, 6.4447246], [3.4036597, 6.4447629],
         [3.4037566, 6.4446945], [3.4036148, 6.4445134], [3.4036739, 6.4444141], [3.403434, 6.444326],
         [3.4034397, 6.4443034], [3.4033534, 6.4442729], [3.4033475, 6.444288], [3.403292, 6.4442718],
         [3.403267, 6.444357], [3.4033079, 6.4443689], [3.4032715, 6.4444265], [3.4032329, 6.4444762],
         [3.4031908, 6.4445214], [3.4031388, 6.4445688]]
COURT = [[3.4032934, 6.4445824], [3.4033528, 6.4446546], [3.4035574, 6.4445021], [3.4034006, 6.4444382],
         [3.403366, 6.444489], [3.4033231, 6.4445464], [3.4032934, 6.4445824]]


def draw(h):
    s = h.site(0)
    part = h.part
    ca, co = -41.6, -102.07          # the curve's centre, metres north and east of the pin
    a0, a1 = 39.5, 67.5              # the front wing runs between these compass bearings from the centre
    r0, r1 = 79.2, 89.5              # its facade and its back wall
    p = []

    def en(e, n):
        return s.at(n, e)

    # The front wing: two storeys under a shallow gabled roof, drawn as stepped bands along the curve.
    p.append(part(s.arc(ca, co, r0, r1, a0, a1), 0, 8.0))
    for k, (i, o, z0, z1) in enumerate(((0.0, 0.0, 8.0, 8.5), (1.3, 1.3, 8.5, 9.0), (2.7, 2.7, 9.0, 9.4), (4.0, 4.1, 9.4, 9.7))):
        p.append(part(s.arc(ca, co, r0 + i, r1 - o, a0 + k * 0.02, a1 - k * 0.02), z0, z1))
    # The verandah on its courtyard side.
    p.append(part(s.arc(ca, co, r1, 92.0, a0 + 0.5, 59.6), 0, 3.6))
    # The stone-faced block in front of the south-east end, wrapping round it.
    stone = [en(-37.6, -4.0), en(-34.8, -13.5), en(-28.7, -11.7), en(-28.1, -13.4), en(-18.5, -10.0), en(-19.1, -7.5),
             en(-28.9, -11.3), en(-33.1, -2.7)]
    p.append(part(stone + [stone[0]], 0, 4.5))
    # The south-east block, between the front wing and the hall.
    se = [en(-19.1, -7.5), en(7.4, 2.3), en(0.9, 13.4), en(-5.5, 12.1), en(-22.8, 5.0), en(-24.9, 3.7)]
    p.append(part(se + [se[0]], 0, 7.5))
    # Round the courtyard's other sides, in the frame of its north-east side.
    n0 = s.at(29.1, -28.1)
    t = h.site(126.9, n0[1], n0[0])
    # The one-storey wing on the north-west side, from the hall to the front wing.
    p.append(part(t.box(-13.4, -0.3, -4.2, 11.5), 0, 4.6, 1.4, 'gabled'))
    # The hall to the north-east, with the small blocks on its outer side.
    p.append(part(t.box(-2.6, 32.8, -24.2, 0.0), 0, 8.6, 1.6, 'hipped'))
    p.append(part(t.box(4.7, 14.2, -29.6, -24.2), 0, 6.5))
    p.append(part(t.box(19.7, 32.9, -30.2, -24.2), 0, 6.5))
    p.append(part(t.box(-13.0, -2.6, -4.2, 0.0), 0, 4.6))
    # Its mark: the front, the glazed upper storey between pilasters under the low roof, the stone block at the right.
    mark = ['..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#...#####',
            '#.#...#####',
            '###########']
    # Seen from the garden, looking north-east at the curved front.
    return {'o': [OUTER, COURT], 'p': p, 'v': 50, 'g': mark}
