"""Institute of Contemporary Arts, Nash House, The Mall, London: the East Terrace of Carlton House Terrace, Nos 10 to 18
(John Nash, 1827 to 1832, stucco; the ICA here since 1968, in the Mall-level basement under the terrace and in No. 12).

The record's building is the whole East Terrace, one listed building ("Numbers 10 to 18 (including the Institute of
Contemporary Arts)", Grade I, Historic England 1209794). OpenStreetMap maps it as one outline (way 369241364, 12 The
Mall, wikidata Q1665153, the ICA), taken here as it is (OpenStreetMap API, 19 Dec 2026): the long Mall-level podium in
front and the houses behind, with the entrance porches on the north side. The ICA's own node (51.50616, -0.13095)
stands at the west end, by the Duke of York Steps; the record's pin is on the building, 35 m from the middle of it.

The massing follows the listing text (31 windows wide in a 5:8:5:8:5 rhythm, three storeys over the terrace with
taller, slightly projecting end pavilions carrying double-height attics, a giant Corinthian order through the ground
and first floors, detached in the middle ranges and engaged on the pavilions, a pediment over the five central bays,
the deep balustraded terrace carried on engaged Greek Doric columns, slate roofs) and three photographs on Wikimedia
Commons: the ICA's door on the Mall at the west end (2004), the terrace from the Mall (21 Mar 2025) and a panorama
from the west end. No published height was found; all heights are estimates from the photographs, scaled by the
ICA's door and by people: the terrace walk 6 m over the Mall with its balustrade to 7 m, the order to 16 m, its
entablature and balustrade to 17.6 m, the main cornice at 21 m with a low slate roof above, the pediment to 24.5 m,
the pavilion attics to 25 m. The houses are drawn from the Mall's level all through; the street on the north side
stands about one storey higher.
`along` runs with the Mall front, east-north-east from the Duke of York Steps towards Admiralty Arch; `out` runs
south-south-east, towards the Mall. The podium's front is at out = 12.2, the pavilions' fronts at out = -3.8.
"""


def draw(h):
    s = h.site(60.1)
    part = h.part
    # OpenStreetMap's outline, in the frame above.
    mapped = [(22.8, -32.9), (31.0, -33.0), (31.0, -40.2), (36.8, -40.3), (36.8, -32.9), (44.6, -32.9), (44.7, -5.8),
              (43.3, -5.8), (43.3, -3.2), (42.3, -3.2), (42.3, -4.0), (39.0, -4.0), (39.0, -3.2), (38.1, -3.2),
              (38.1, -4.0), (34.6, -4.0), (34.6, -3.2), (33.7, -3.2), (33.7, -4.0), (31.0, -4.0), (31.0, -3.2),
              (30.0, -3.2), (30.0, -4.0), (27.0, -4.0), (27.0, -3.2), (26.2, -3.2), (26.2, -4.0), (23.7, -4.0),
              (23.7, 0.3), (46.6, 0.3), (46.6, 12.3), (-91.7, 12.2), (-91.8, -8.3), (-91.8, -19.7), (-91.7, -36.3),
              (-84.3, -36.3), (-84.3, -33.6), (-82.9, -33.6), (-82.9, -16.5), (-80.9, -16.5), (-80.9, -3.5),
              (-79.2, -3.5), (-79.2, 0.2), (-54.6, 0.3), (-54.6, -3.0), (-57.9, -3.0), (-57.9, -3.7), (-61.7, -3.7),
              (-61.8, -3.0), (-62.7, -3.0), (-62.7, -3.7), (-65.5, -3.7), (-65.5, -3.0), (-66.7, -3.0),
              (-66.7, -3.7), (-69.6, -3.7), (-69.6, -3.1), (-70.4, -3.1), (-70.4, -3.8), (-73.5, -3.8),
              (-73.5, -3.1), (-74.2, -3.1), (-74.2, -3.8), (-76.9, -3.8), (-76.9, -3.1), (-77.9, -3.1),
              (-77.9, -11.9), (-79.3, -11.9), (-79.2, -29.9), (-77.8, -29.9), (-77.8, -37.6), (-73.6, -37.6),
              (-73.6, -41.0), (-69.0, -41.0), (-69.1, -37.8), (-57.7, -37.7), (-57.7, -41.0), (-53.7, -41.0),
              (-53.7, -28.0), (-46.8, -28.0), (-46.8, -31.2), (-37.3, -31.2), (-37.3, -28.0), (-23.4, -27.9),
              (-23.4, -31.2), (-14.8, -31.2), (-14.8, -30.5), (-12.2, -30.6), (-12.2, -27.9), (0.2, -28.0),
              (0.2, -30.9), (16.5, -30.9), (16.5, -28.0), (22.9, -28.0)]
    W0, W1 = -79.2, -55.0          # the west pavilion, Nos 10 and 11 (the British Academy)
    E0, E1 = 23.7, 44.7            # the east pavilion, No. 18
    C0, C1 = -25.6, -6.6           # the five pedimented central bays
    FRONT, WALL = -3.8, -5.5       # pavilions' front; the middle ranges' wall, behind the detached columns
    p = []
    # The Mall-level podium under the terrace walk (the ICA and the Mall Galleries), and its balustrade.
    p.append(part(s.box(-91.7, 46.6, FRONT, 12.2), 0, 6.0))
    p.append(part(s.box(-91.7, 46.6, 11.6, 12.2), 6.0, 7.0))
    p.append(part(s.box(-91.7, -91.1, FRONT, 12.2), 6.0, 7.0))
    # The flank by the Duke of York Steps, level with the terrace.
    p.append(part(s.ring([(-91.7, FRONT), (-91.7, -36.3), (-84.3, -36.3), (-84.3, -33.6), (-82.9, -33.6),
                          (-82.9, -16.5), (-80.9, -16.5), (-80.9, FRONT)]), 0, 7.0))
    # The houses, front to the north porches, up to the main cornice.
    rear = [(-79.3, -11.9), (-79.2, -29.9), (-77.8, -29.9), (-77.8, -37.6), (-73.6, -37.6), (-73.6, -41.0),
            (-69.0, -41.0), (-69.1, -37.8), (-57.7, -37.7), (-57.7, -41.0), (-53.7, -41.0), (-53.7, -28.0),
            (-46.8, -28.0), (-46.8, -31.2), (-37.3, -31.2), (-37.3, -28.0), (-23.4, -27.9), (-23.4, -31.2),
            (-14.8, -31.2), (-14.8, -30.5), (-12.2, -30.6), (-12.2, -27.9), (0.2, -28.0), (0.2, -30.9), (16.5, -30.9),
            (16.5, -28.0), (22.9, -28.0), (22.8, -32.9), (31.0, -33.0), (31.0, -40.2), (36.8, -40.3), (36.8, -32.9),
            (44.6, -32.9)]
    houses = [(44.7, FRONT), (E0, FRONT), (E0, WALL), (W1, WALL), (W1, FRONT), (W0, FRONT)] + rear
    p.append(part(s.ring(houses), 0, 21.0))
    # The giant Corinthian order of the middle ranges: detached columns on the terrace, one at each bay, under the
    # entablature and its balustrade.
    n = 21
    for i in range(n + 1):
        a = W1 + 0.6 + i * (E0 - W1 - 1.2) / n
        p.append(part(s.circle(a, -2.6, 0.55, 8), 6.0, 16.0))
    p.append(part(s.box(W1, E0, -3.3, -1.9), 16.0, 17.6))
    # The pediment over the five central bays, its ridge running back from the park.
    q = part(s.box(C0, C1, -10.0, -3.3), 21.0, 24.5, 3.0, 'gabled')
    q[6] = 1
    p.append(q)
    # The low slate roofs of the houses behind the cornice.
    p.append(part(s.box(W1, E0, -27.0, -7.0), 21.0, 23.0, 2.0, 'hipped'))
    # The end pavilions: their double-height attics over the front rooms, the slate roof behind.
    for a0, a1, back in ((W0, W1, -37.0), (E0, E1, -32.0)):
        p.append(part(s.box(a0, a1, -18.0, FRONT), 21.0, 25.0))
        p.append(part(s.box(a0 + 1.0, a1 - 1.0, back, -18.0), 21.0, 23.0, 2.0, 'hipped'))
    return {
        'o': [s.ring(mapped)],
        'p': p,
        'v': 330,
        'g': ['##...#...##',
              '##..###..##',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########'],
    }
