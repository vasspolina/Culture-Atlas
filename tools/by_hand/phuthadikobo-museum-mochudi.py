"""Phuthadikobo Museum, Phuthadikobo Hill, Mochudi: the Bakgatla National School, built by the regiments of Kgosi
Isang Pilane in 1921-23 in the Cape Dutch manner, a museum since 1976. One tall floor in a U: a front range between
two wings whose ends rise in gables on the entrance side, a verandah between the gables, and the wings running back
under hipped ends round a court with verandahs on three sides, open to the edge of the hill.

The ground is read off Esri World Imagery (zoom 18): the red roof is about 28 m across the court side, 26 m deep,
the court opening south-west. OpenStreetMap's way 305988198 has the same U with the same south corner but draws it
36 by 29 m, larger than the roof. The fronts come from photographs tied to the museum by the school's name plate on
the gable and the museum's own pages (Wikipedia, the museum's Facebook page, prodafrica.com, Mmegi). The widths of
the gabled ends (6.7 m of the 28) are taken from a square-on view of the front. Nothing is published for the
heights. Read from that view against the widths: gables about 7.5 m, eaves 4.6 m, verandah roofs about 3 m. Estimated:
the ridge (7.4 m), the depth of the front range and of the verandahs.

`along` runs with the entrance front (bearing 122.9, south-east), `out` runs back from it, south-west, to the court's
open end; both from the north corner.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(122.9, lat + 26.0 / 111320, lon - 13.9 / 101390)
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    W, L, G = 28.0, 26.0, 6.7
    for a in (0, W - G):
        add(a, a + G, 0, L, 0, 4.6)
        add(a, a + G, 0, 20, 4.6, 7.4, 2.8, 'gabled')       # the gable on the entrance side
        add(a, a + G, 13, L, 4.6, 7.4, 2.8, 'hipped')       # the hipped end on the court side
    # The front range and its roof, running into the wings' roofs.
    add(G, W - G, 2.5, 9.2, 0, 4.6)
    add(G - 3.3, W - G + 3.3, 2.5, 9.2, 4.6, 7.4, 2.8, 'gabled')
    # Verandahs: between the gables, and round the court.
    p.append(s.slope(((G, .3), (W - G, .3)), ((G, 2.5), (W - G, 2.5)), 2.7, 3.2))
    p.append(s.slope(((G, 11.5), (W - G, 11.5)), ((G, 9.2), (W - G, 9.2)), 2.7, 3.2))
    p.append(s.slope(((G + 2.3, 11.5), (G + 2.3, L)), ((G, 11.5), (G, L)), 2.7, 3.2))
    p.append(s.slope(((W - G - 2.3, 11.5), (W - G - 2.3, L)), ((W - G, 11.5), (W - G, L)), 2.7, 3.2))
    for i in range(1, 6):
        a = G + (W - 2 * G) * i / 6
        add(a - .12, a + .12, .4, .64, 0, 2.7)
        add(a - .12, a + .12, 11.2, 11.44, 0, 2.7)

    outline = [s.ring([(0, 0), (G, 0), (G, .3), (W - G, .3), (W - G, 0), (W, 0), (W, L), (W - G - 2.3, L),
                       (W - G - 2.3, 11.5), (G + 2.3, 11.5), (G + 2.3, L), (0, L)])]
    # Two gabled ends, the long roof and the verandah between them.
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': outline, 'p': p, 'v': 235, 'g': mark}
