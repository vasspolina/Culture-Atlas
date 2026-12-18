"""April 25 House of Culture, Pipa Street, Moranbong, Pyongyang (built from April 1974, opened 7 October 1975;
architect not published).

The congress hall of the party: a long white block on a podium, its short east end the front, a row of tall square
piers between solid corner pavilions under a heavy flat cornice, and two smaller tiers set back above it, each with
its own cornice. From two photographs of the front, both taken from the east: Wikimedia Commons
"Palais des congrès Pyongyang.jpg" (the front and the start of the south side, close) and a Koryo Tours picture from
further off (the three tiers in outline). The west end, the long sides beyond their first bays and the roof were not
seen in any picture. Published (Wikipedia, Koryo Tours): about 105 m across the front, 176 m deep, almost 50 m high,
halls of 6,000, 1,100 and 600 seats. The plan is OpenStreetMap's outline, way 26729355, named for the building:
181 m deep and 112 m across, with a 96 m terrace on the east end, a 55 m block stepping out of the west end and a
shallow step in the middle of each long side. Every height is an estimate, set so that the top comes just under
the published 50 m and the podium, piers and tiers keep the proportions of the photographs. Estimated too: the
setbacks of the tiers, the number and spacing of the piers along the sides (fourteen are counted on the front), the
height of the west block and of the side steps (drawn as low porches). No stage tower is drawn, since none is in any picture. The pin lies on the building, near its middle. `along`
runs from the back (west) to the front (east, bearing 74.8); `out` runs to the south side; the front is at
along = 90.7.
"""


def draw(h):
    s = h.site(74.8, 39.058, 125.749)
    part = h.part
    W, E = -90.5, 90.7            # the back and the front of the main block
    N, S = -56.3, 56.1            # its long sides
    POD, EAVE, TOP = 10.0, 33.0, 36.0
    # The ground it covers, as mapped, with the front steps added.
    plan = [(W, S), (W, 33.1), (-83.0, 33.1), (-83.0, 27.6), (-106.9, 27.6), (-106.9, -27.4), (-83.0, -27.4),
            (-83.0, -33.1), (W, -33.1), (W, N), (-35.8, N), (-35.8, -61.5), (31.8, -61.5), (31.8, N), (E, N),
            (E, -47.9), (95.8, -47.9), (95.8, 48.1), (E, 48.1), (E, S), (31.8, S), (31.8, 61.4), (-35.8, 61.4),
            (-35.8, S)]
    p = []
    # The podium under everything, with the terrace on the front, and the broad steps down from it.
    p.append(part(s.ring(plan), 0, POD))
    p.append(part(s.box(95.8, 102.0, -40.0, 40.0), 0, 6.0))
    p.append(part(s.box(102.0, 108.0, -40.0, 40.0), 0, 2.5))
    # The block behind the back: lower than the cornice.
    p.append(part(s.box(-106.9, W, -27.4, 27.6), POD, 28.0))
    # The walls behind the piers.
    p.append(part(s.box(W, E - 5.5, N + 4.5, S - 4.5), POD, EAVE))
    # The solid corner pavilions, front and back.
    for a0, a1 in ((E - 9.0, E), (W, W + 9.0)):
        p.append(part(s.box(a0, a1, N, N + 10.0), POD, EAVE))
        p.append(part(s.box(a0, a1, S - 10.0, S), POD, EAVE))
    # The front: fourteen square piers between the pavilions.
    o0, o1 = N + 10.0, S - 10.0
    for i in range(14):
        o = o0 + (o1 - o0) * (i + 0.5) / 14
        p.append(part(s.box(E - 2.4, E - 0.4, o - 1.0, o + 1.0), POD, EAVE))
    # The long sides: piers between the pavilions.
    a0, a1 = W + 9.0, E - 9.0
    for o in (N + 1.4, S - 1.4):
        for i in range(14):
            a = a0 + (a1 - a0) * (i + 0.5) / 14
            p.append(part(s.box(a - 1.0, a + 1.0, o - 1.0, o + 1.0), POD, EAVE))
    # The heavy cornice, standing out past the walls.
    p.append(part(s.box(W - 1.5, E + 1.5, N - 1.5, S + 1.5), EAVE, TOP))
    # The second tier and its cornice.
    p.append(part(s.box(W + 9.0, E - 11.0, N + 11.0, S - 11.0), TOP, 40.0))
    p.append(part(s.box(W + 7.0, E - 9.0, N + 9.0, S - 9.0), 40.0, 41.5))
    # The third tier and its cornice.
    p.append(part(s.box(W + 20.0, E - 24.0, N + 22.0, S - 22.0), 41.5, 44.0))
    p.append(part(s.box(W + 18.5, E - 22.5, N + 20.5, S - 20.5), 44.0, 45.0))
    # No stage tower is drawn: none shows in any photograph seen.
    o = s.ring(plan[:15] + [(E, -47.9), (95.8, -47.9), (95.8, -40.0), (108.0, -40.0), (108.0, 40.0), (95.8, 40.0)]
               + plan[17:])
    # Its mark: the piers between the corner pavilions on the podium, the cornice, the two tiers above.
    mark = ['...#####...',
            '..#######..',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###########']
    # The front faces east-north-east, so the camera looks west-south-west.
    return {'o': [o], 'p': p, 'v': 255, 'g': mark}
