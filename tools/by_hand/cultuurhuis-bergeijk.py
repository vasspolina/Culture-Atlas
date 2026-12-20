"""Cultuurhuis Bergeijk, Domineestraat 8a, Bergeijk: the Teutenhuis, a Kempen longhouse (langgevelboerderij) built in
1722 for a family of travelling traders (teuten), with the farm part added in 1893. The roof and the farm part were
largely rebuilt after a fire in 1945. Rijksmonument 515188.

The record runs tours of Rietveld's Van Daalen House, but its own museum is in this house. OpenStreetMap's way
278514604 is named "Cultuurhuis Bergeijk" (tourism=museum, start_date 1722), and the pin sits on it.

Sources: the Rijksmonumentenregister entry 515188. It gives one storey under a saddle roof, with shouldered gables on
the house and a pointed gable on the farm part. The house's front pitch is glazed dark Mulden tiles and the farm part
has orange-red tiles. It also mentions a central hearth chimney on the ridge and a detached barn standing parallel
behind. Photograph seen: Wikimedia Commons "Teutenhuis Domineestraat 8 Bergeijk Monument 515188" (2011), taken from the
west end. It shows the north front with the dark-roofed house running east and the orange-roofed farm part at the
west end, its eave a little higher. OpenStreetMap's outline, 38.8 by 9.1 m, is used as it is.
Published: the plan (from the BAG outline), one storey, the roof forms. Estimated: every height (house eave 3.0 m,
ridge 8.4 m; farm part eave 3.4 m, ridge 8.7 m, from a roof of about 50 degrees on the 9.1 m depth). Also estimated:
where the farm part ends (16 m from the west gable, judged from the photograph and six bays of the house front) and
the chimney positions. The detached barn behind (south) is not drawn.

Frame: h.site(81.2) at the outline's north-west corner. `along` runs east-north-east along the north front, from the
west gable. `out` runs south, into the depth of the house, in metres.
"""

NW = (51.3225639, 5.3622017)
BEARING = 81.2
DEPTH = 9.1
LONG = 38.8
SPLIT = 16.0   # farm part 0..SPLIT, house SPLIT..LONG


def draw(h):
    s = h.site(BEARING, *NW)
    part = h.part
    o = [s.ring([(0.0, 9.17), (0.0, 0.0), (38.82, 0.0), (38.83, 9.08)])]
    p = [
        part(s.box(0, SPLIT, 0, DEPTH), 0, 8.7, 5.3, 'gabled'),          # farm part (1893, rebuilt after 1945)
        part(s.box(SPLIT, LONG, 0, DEPTH), 0, 8.4, 5.4, 'gabled'),       # house of 1722
        part(s.box(26.0, 26.9, 4.1, 5.0), 7.0, 9.4),                     # central hearth chimney
        part(s.box(36.8, 37.6, 4.2, 4.9), 7.0, 9.1),                     # east chimney
        part(s.box(SPLIT - 0.5, SPLIT + 0.4, 4.2, 4.9), 7.5, 9.2),       # chimney at the join
    ]
    # Its mark: a long low brick house under one saddle roof, a chimney on the ridge.
    mark = ['......#....',
            '....#####..',
            '..#########',
            '.##########',
            '.#.#.#.#.##',
            '.##########',
            '.#.#.#.#.##']
    # Looking south at the north front, as in the photograph.
    return {'o': o, 'p': p, 'v': 171, 'g': mark}
