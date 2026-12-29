"""Centre d'Art d'Escaldes-Engordany (CAEE), Andorra: a granite hall by Celesti Gusi, built 1932-34 for the monks of
Montserrat as the garage of the Hotel Valira and a school, later the Cinema Valira, now the parish's art centre.

Sources: visitandorra.com (architect, dates, uses); OpenStreetMap's outline (way 968858237); a Flickr photograph of the
corner of Avinguda Carlemany that shows both free sides; Esri's aerial view for the ridge.
Measured: the plan (OpenStreetMap, 17.9 x 26.1 m). No height is published. Read off the photograph, scaled by a person
standing at the corner: the steel band 7.0 m, the eaves 12.6 m, the ridge 15.6 m, good to about 1 m.
`along` runs east along the avenue (bearing 80) from the south-west corner; `out` runs from the front into the avenue, so
the building lies at out < 0.
"""


def draw(h):
    s = h.site(80, 42.5088 - 4.6 / 111320, 1.5416 - 56.7 / 82065.0)
    W, D, t = 17.9, 26.1, 0.6
    p = []

    def add(a0, a1, o0, o1, lo, hi, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), lo, hi, roof, shape))

    add(t, W, -D, -t, 0, 7.0)                                  # the ground floor, inside its walls
    # south wall: door, great arch
    for a0, a1, lo in ((0, 1.5, 0), (4.6, 7.8, 0), (12.0, W, 0), (1.5, 4.6, 3.7), (7.8, 12.0, 4.6)):
        add(a0, a1, -t, 0, lo, 7.0)
    add(7.8, 8.6, -t, 0, 3.4, 4.6)                             # the shoulders of the arch
    add(11.2, 12.0, -t, 0, 3.4, 4.6)
    # west wall: wide door, great arch
    for o0, o1, lo in ((0.7, 4.9, 3.7), (4.9, 10.7, 0), (10.7, 14.6, 4.6), (14.6, D, 0)):
        add(0, t, -o1, -o0, lo, 7.0)
    add(0, t, -11.5, -10.7, 3.4, 4.6)
    add(0, t, -14.6, -13.8, 3.4, 4.6)
    add(0, W, -D, 0, 7.0, 12.6)                                # the upper floors
    add(-0.15, W, -D, 0.15, 6.7, 7.4)                          # the steel band with the name
    add(-0.7, W + 0.3, -D, 0.8, 12.6, 15.6, 3.0, 'gabled')     # slates, ridge running back from the avenue
    add(14.2, 17.4, 0, 2.2, 3.6, 5.2, 1.3, 'gabled')           # the hood over the side door
    mark = ['....###....',
            '..#######..',
            '###########',
            '#.........#',
            '#.##...##.#',
            '#.........#',
            '###########',
            '#.....###.#',
            '#.##.#...##',
            '#.##.#...##']
    return {'o': [s.box(0, W, -D, 0)], 'p': p, 'v': 35, 'g': mark}
