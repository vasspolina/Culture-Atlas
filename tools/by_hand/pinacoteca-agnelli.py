"""Pinacoteca Agnelli, Turin: the Scrigno, the steel picture box Renzo Piano set on the roof of the Lingotto (2002), and
the Lingotto factory it stands on (Giacomo Matte-Trucco, 1916 to 1923, ramps 1924 to 1926; converted by Renzo Piano
Building Workshop from 1985: the Bolla meeting room and helipad 1994, the Scrigno 2002).

The gallery runs down through six floors of the factory, and its collection hangs in the box on the roof, so the space
it occupies is the Lingotto itself. No other hand-drawn building covers the Lingotto (no other file names it, and this
is the only record on it), so the whole factory is drawn here, once.

The Lingotto is two long five-storey bodies, about 24 m deep, joined at both ends and by three transverse arms, round
four courtyards (three glazed over low, the third from the south open, a garden); the test track runs round the roof
on the long bodies, turning on banked curves at both ends, reached by two spiral ramps (the south one in its own block
at the south end, the north one an oval beside the north end). On the roof stand the Bolla, a glass sphere over the
second courtyard with the helipad disc beside it, and, over the arm between the third and fourth courtyards, the
Scrigno under its glass "flying carpet" canopy.

Sources: OpenStreetMap (relation 14033031 "Lingotto" for the outline and the open courtyard, building parts for the
Scrigno, Bolla, helipad, ramps and the north buildings; assets/buildings/pinacoteca-agnelli.json before this file,
taken over below in this file's frame), Esri World Imagery (the track, the curves, the glazed courts, the Scrigno's
canopy, the Bolla and helipad, the north ramp), RPBW's project page and Wikipedia.
Published: about 500 m long, five storeys; the Bolla 14 m across and 8 m high; the Scrigno box 450 m2 under a canopy of
1,000 m2 about 1 m above it; Wikipedia gives the Scrigno 34 m up. Estimated: the track deck at 28 m (a Pista 500 page
gives 28 m for the roof), the banked curves rising to 31.5 m, the box from 30.5 to 37.5 m and the canopy 38.5 to 39.5
m, the Bolla from 30 m, the helipad at 31 m, the glazed courtyard roofs at 8 m, the north buildings at 24 and 16 m.

`along` runs north-north-east (bearing 21.3) with the long bodies, from the south end of the factory (along = 0) to
its north end (507); `out` runs east-south-east, from the west front (0) to the Via Nizza front (81). The origin is the
factory's south-west corner. The pin stands on the Scrigno.
"""

LAT, LON, BEARING = 45.030045, 7.663783, 21.3
DECK = 28.0          # the roof and the test track

OUTER = [(-31.0, 67.5), (-29.5, 12.5), (0.0, 12.5), (0.0, 0.0), (501.0, 0.0), (507.0, 0.5), (507.0, 13.5),
         (533.0, 13.5), (533.0, 0.0), (540.0, 0.0), (540.0, -11.5), (533.0, -11.5), (533.5, -88.5), (567.0, -89.5),
         (566.0, -11.0), (557.5, -11.5), (558.0, 0.0), (564.5, 0.0), (564.5, 111.0), (532.5, 112.0), (532.0, 70.0),
         (507.0, 70.5), (507.5, 82.0), (0.0, 81.0), (-0.5, 67.0)]
COURT = [(362.0, 21.5), (361.5, 31.0), (347.5, 31.0), (347.5, 50.5), (361.0, 50.0), (361.5, 61.5), (266.0, 61.5),
         (266.0, 21.5)]
NORTH_RAMP = [(527.5, 34.5), (527.5, 45.0), (525.5, 48.0), (522.5, 50.0), (519.5, 50.5), (515.5, 48.5), (513.5, 45.0),
              (513.5, 34.0), (514.5, 31.0), (518.0, 29.5), (521.0, 28.5), (524.0, 29.5), (526.0, 31.5)]
NORTH = [   # the north buildings, as OpenStreetMap maps them, with estimated heights
    ([(477.0, 81.5), (495.0, 81.5), (495.0, 75.5), (501.0, 69.5), (501.5, 63.0), (532.0, 63.5), (532.5, 112.0),
      (564.5, 111.0), (564.5, 0.0), (533.0, 0.0), (533.0, 17.5), (501.5, 17.5), (502.0, 12.0), (495.5, 5.5),
      (495.5, 0.0), (477.0, 0.0), (476.5, 4.5), (479.5, 25.0), (483.0, 28.5), (483.5, 54.0), (478.0, 58.0)], 0, 24.0),
    ([(557.5, -11.5), (533.0, -11.5), (533.5, -88.5), (567.0, -89.5), (566.0, -11.0)], 0, 24.0),
    ([(543.0, -16.5), (556.5, -16.5), (556.5, -82.5), (543.0, -82.5)], 24.0, 25.5),
    ([(554.5, 9.0), (555.0, 70.5), (538.0, 70.5), (537.5, 9.0)], 0, 16.0),
    ([(558.0, 0.0), (540.0, 0.0), (540.0, -11.5), (557.5, -11.5)], 3.2, 6.4),
]


def draw(h):
    s = h.site(BEARING, LAT, LON)
    P = h.part
    p = []
    # the two long bodies, the end blocks and the three transverse arms, all up to the track deck
    p.append(P(s.box(0, 507, 0, 24.5), 0, DECK))
    p.append(P(s.box(0, 507, 57, 81), 0, DECK))
    for a0, a1 in ((0, 24), (102, 144), (241, 266), (362, 386), (483, 507)):
        p.append(P(s.box(a0, a1, 24.5, 57), 0, DECK))
    p.append(P(s.box(347.5, 362, 31, 50.5), 0, DECK))     # the gallery's lower floors, into the open court
    # the glazed courtyards (the third, 266 to 362, is open)
    for a0, a1 in ((24, 102), (144, 241), (386, 483)):
        p.append(P(s.box(a0, a1, 24.5, 57), 0, 8.0, 1.5, 'gabled'))
    # the banked curves of the track at both ends
    p.append(P(s.arc(40.5, 40.5, 30, 40.5, 90, 270), DECK, 31.5))
    p.append(P(s.arc(466.5, 40.5, 30, 40.5, -90, 90), DECK, 31.5))
    # the south ramp block and the north ramp
    p.append(P(s.ring([(0.0, 12.5), (-0.5, 67.0), (-28.0, 67.5), (-27.0, 12.5)]), 0, DECK))
    p.append(P(s.circle(-13.5, 40, 12), DECK, 30.5))
    p.append(P(s.ring(NORTH_RAMP), 0, DECK))
    # the Bolla on its beam, and the helipad
    p.append(P(s.box(128, 156, 39, 42), DECK, 30.0))
    p.append(P(s.circle(149, 40.5, 7), 30.0, 38.0, 7.0, 'dome'))
    p.append(P(s.circle(135.5, 40.5, 1.5, 12), DECK, 30.5))
    p.append(P(s.circle(135.5, 40.5, 9), 30.5, 31.2))
    # the Scrigno: its legs, the box, and the glass canopy over it
    for a in (364, 384):
        for o in (35, 46):
            p.append(P(s.box(a - 1, a + 1, o - 1, o + 1), DECK, 30.5))
    p.append(P(s.box(359, 389, 33, 48), 30.5, 37.5))
    p.append(P(s.box(358, 390, 33, 48), 37.5, 38.5))
    p.append(P(s.box(348, 401, 31, 51), 38.5, 39.5))
    # the north buildings
    for ring, base, top in NORTH:
        p.append(P(s.ring(ring), base, top))
    return {
        'o': [s.ring(OUTER), s.ring(COURT)],
        'p': p,
        'v': 291,
        'g': [
            '...........',
            '...........',
            '......#####',
            '.##....###.',
            '####...#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...........',
        ],
    }
