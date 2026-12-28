"""Kirsten Kjaers Museum, Langvad near Froestrup: a smallholding that John Anderson and Harald Fuglsang turned into a museum (opened
1981) and kept adding to for some thirty years (kkmuseum.dk).

Red boarded and white walls under low grey roofs: the gabled house on the east, a flat glazed entrance, the galleries round two
small light courts, and the concert hall on the south-west, the tallest part.
Plan: OpenStreetMap's outline, split by the Esri picture. Seen in photographs (kkmuseum.dk, visitdenmark.com): the entrance side
from the lawn, with the hipped roof of the south gallery, and the east house's south gable; their heights are estimated from the
doors (south gallery: eaves 2.7 m, ridge 5.5 m; east house: 2.6 and 4.7 m). The concert hall (eaves 5, ridge 7.2 m) shows only
from the side and inside. The north and west galleries and the middle room are seen from above only: their heights are guesses.
Skylights and solar panels are left out.
`along` runs east by south, `out` south toward the concert hall's gable.
"""


def draw(h):
    B = 103.5
    s = h.site(B, 57.075534, 8.958167)
    p = []

    def add(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    # The east house with its three short arms, and the flat entrance.
    add(10.6, 21.9, -13.6, 3.5, 0, 4.7, 2.1, 'gabled')
    add(16.2, 28.4, -13.6, -7.1, 0, 4.4, 1.8, 'gabled')
    add(9.4, 17.4, -19.4, -13.6, 0, 4.2, 1.6, 'gabled')
    p[-1][6] = 1
    add(21.3, 30.3, -20.9, -13.6, 0, 4.2, 1.6, 'gabled')
    add(4.8, 10.6, -4.7, 0, 0, 2.9)
    # Galleries: north, west, the piece reaching north, the one between the courts, the middle room.
    add(-13.5, 6.7, -6.3, -.2, 0, 5, 2.3, 'gabled')
    add(-30.6, -22, -9.7, 18.4, 0, 4.3, 1.6, 'gabled')
    add(-21.2, -12.7, -11.3, -2, 0, 4.8, 2, 'gabled')
    add(-22, -17.3, -2, 11.5, 0, 3.8)
    add(-14.2, -11.2, -.2, 7, 0, 2.7)
    add(-22, -13, 11.5, 17, 0, 3)
    # South gallery: a low skirt and the steeper hipped roof on it; the gallery's end toward the lawn.
    add(-13, 4.8, 6.2, 12.3, 0, 5.5, 2.5, 'hipped')
    add(-1, 4.8, -.2, 6.2, 0, 3)
    add(-13, .9, 12.3, 16.4, 0, 2.7)
    # The concert hall and its lower side aisle.
    add(-25.2, -12.6, 17, 37, 0, 7.2, 2.2, 'gabled')
    add(-12.6, -5.9, 16.4, 37, 0, 2.8)
    o = [s.ring([(-5.9, 37), (-25.2, 37), (-25.2, 18.4), (-30.6, 18.4), (-30.6, -9.7), (-21.2, -9.7), (-21.2, -11.3), (-12.7, -11.3),
                 (-12.7, -6.3), (6.7, -6.3), (6.7, -4.7), (10.6, -4.7), (10.6, -13.6), (9.4, -13.6), (9.4, -19.4), (17.4, -19.4),
                 (17.4, -13.6), (21.3, -13.6), (21.3, -20.9), (30.3, -20.9), (30.3, -13.6), (28.4, -13.6), (28.4, -7.1), (21.9, -7.1),
                 (21.9, 3.5), (10.6, 3.5), (10.6, 0), (4.8, 0), (4.8, 12.3), (.9, 12.3), (.9, 16.4), (-5.9, 16.4)])]
    mark = ['.###.......',
            '######...#.',
            '#######.###',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the lawn before the entrance.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
