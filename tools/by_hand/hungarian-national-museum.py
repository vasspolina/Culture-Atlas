"""Hungarian National Museum, Múzeum körút 14-16, Budapest (Mihály Pollack, 1837-1847).

From OpenStreetMap's outline (relation 12963: a rectangle of 110 by 72 m with two inner courts and the portico's
stair projecting 15 m towards Múzeum körút), the view of the main front from the garden (Wikimedia Commons,
"Magyar Nemzeti Múzeum.jpg", 2006) and the close view of the pediment ("Budapest, Magyar Nemzeti Múzeum.jpg").
The plan is OpenStreetMap's; no heights are published, so all are estimated from the photograph against the people on
the stair: the stair rises about 3.5 m, the eight Corinthian columns (two rows deep) about 14 m, the entablature to
about 20 m and the pediment's apex to about 26 m; the three-storey wings reach their cornice at about 19 m under a low
hipped roof. The low dome over the domed hall behind the portico, between the two courts, is placed and sized by
estimate (about 18 m across, to 28 m). `along` runs up the front from the south-west corner (0) to the north-west
corner (110), bearing 349.7; `out` runs east from the front (0) into the building (72); the stair reaches out = -15.3.
"""


def draw(h):
    s = h.site(349.7, 47.4906471, 19.0626448)
    part = h.part
    p = []
    # The four wings round the two courts, and the middle tract between the courts.
    p.append(part(s.box(0, 110, 0, 19.2), 0, 23.0, 4.0, 'hipped'))
    p.append(part(s.box(0, 110, 53.5, 72), 0, 23.0, 4.0, 'hipped'))
    p.append(part(s.box(0, 17.3, 0, 72), 0, 23.0, 4.0, 'hipped'))
    p.append(part(s.box(91.2, 110, 0, 72), 0, 23.0, 4.0, 'hipped'))
    p.append(part(s.box(44.1, 64.1, 19, 53.5), 0, 23.0, 4.0, 'hipped'))
    # The dome over the domed hall: a drum just above the roofs and a shallow cap.
    p.append(part(s.circle(54.6, 30.0, 9.0), 19.0, 24.0))
    p.append(part(s.circle(54.6, 30.0, 9.0), 24.0, 28.0, 4.0, 'dome'))
    # The stair, in three flights, between its two cheek walls.
    for k, (o0, top) in enumerate(((-15.3, 1.2), (-12.8, 2.4), (-10.3, 3.5))):
        p.append(part(s.box(37.0, 72.2, o0, 0), 0, top))
    p.append(part(s.box(36.0, 37.6, -15.3, 0), 0, 4.2))
    p.append(part(s.box(71.6, 73.2, -15.3, 0), 0, 4.2))
    # The portico: eight columns in front, the outer ones repeated in a second row, under the entablature.
    xs = [40.5 + i * (68.7 - 40.5) / 7 for i in range(8)]
    for x in xs:
        p.append(part(s.circle(x, -6.6, 0.8, 12), 3.5, 17.6))
    for x in (xs[0], xs[-1]):
        p.append(part(s.circle(x, -2.6, 0.8, 12), 3.5, 17.6))
    p.append(part(s.box(39.4, 69.8, -7.8, 0), 17.6, 20.0))
    # The pediment and the portico's roof, its ridge running back into the building.
    p.append(part(s.box(39.4, 69.8, -7.8, 27.0), 20.0, 26.0, 6.0, 'gabled'))
    # The ground the building covers, as OpenStreetMap outlines it.
    outer = s.ring([(0, 0), (26.2, 0.2), (35.9, 0.2), (36.0, -15.3), (73.2, -15.2), (73.1, -0.2), (110, 0), (109.5, 72.1),
                    (-0.4, 71.5)])
    # Its mark: the pediment on eight columns above the stair.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the garden on Múzeum körút, the camera looking east-north-east at the west front.
    return {'o': [outer], 'p': p, 'v': 80, 'g': mark}
