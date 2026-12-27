"""Sara Hildén Art Museum, Särkänniemi, Tampere: the concrete museum opened in 1979 above lake Näsijärvi.

The planned move to the Finlayson area was given up in January 2024 (tampere.fi), so this is the museum. It steps down a
slope: from the east one sees a single low storey with the entrance, from the lawn on the lake side two tall concrete
boxes over a recessed glazed ground floor. The galleries are boxes with a band of high windows under a thin flat roof.

Sources: the City of Tampere's open building parts (geodata.tampere.fi, building 103409469A): the plan, the parts that
overhang and their undersides (106.0 m, 110.0 m), the lowest base (101.8 m) and the roof (115.7 m), given as good to 0.5 m;
two photographs on finnisharchitecture.fi (from the lawn to the north-east, from the entrance side to the east) and one of
Visit Tampere's; Esri satellite imagery for which roofs stand higher. Estimated from the photographs: the height of
the lower roofs (about 2 m under the galleries') and of the window band. Heights are above the lowest ground, 101.8 m; at
the entrance the ground is about 7.5 m higher.

`along` runs north, `out` runs east, from the record's pin.
"""


def draw(h):
    s = h.site(0, 61.505139, 23.740556)
    part = h.part

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)
    p = []

    def gallery(e0, e1, n0, n1, base=4.2, top=13.9):
        p.append(part(box(e0, e1, n0, n1), base, top - 1.6))
        p.append(part(box(e0 + 0.35, e1 - 0.35, n0 + 0.35, n1 - 0.35), top - 1.6, top - 0.45))
        p.append(part(box(e0 - 0.15, e1 + 0.15, n0 - 0.15, n1 + 0.15), top - 0.45, top))
    # The recessed ground floor under the galleries: north-west, north-east, south-west, south.
    p.append(part(box(-14.5, 4.0, 9.4, 18.1), 0, 4.2))
    p.append(part(box(7.7, 20.2, 4.8, 15.9), 0, 4.2))
    p.append(part(box(-15.6, -7.8, -11.5, 7.0), 0, 4.2))
    gallery(-14.6, 4.0, 9.4, 22.2)
    gallery(7.7, 20.2, 4.8, 17.4)
    gallery(-19.2, -7.8, -11.5, 7.0)
    # The corner piers that carry the overhang to the lawn.
    p.append(part(box(2.8, 4.0, 18.1, 22.2), 0, 4.2))
    p.append(part(box(18.6, 20.2, 15.9, 17.4), 0, 4.2))
    # The lower middle, with a slightly raised roof over the hall, and the south rooms.
    p.append(part(box(-7.8, 16.9, -11.4, 9.4), 0, 11.9))
    p.append(part(box(4.0, 7.7, 9.4, 15.9), 0, 11.9))
    p.append(part(box(-4.5, 6.5, -4.0, 5.5), 11.9, 12.7))
    p.append(part(box(-5.4, 12.9, -17.5, -11.4), 0, 12.3))
    p.append(part(box(-0.5, 8.1, -18.8, -17.5), 0, 12.3))
    # The entrance wing to the east, its end a little higher and wider.
    p.append(part(box(16.9, 34.0, -11.3, 0.1), 0, 11.6))
    p.append(part(box(34.0, 41.6, -12.6, -1.1), 0, 12.0))
    p.append(part(box(41.6, 42.8, -12.6, -1.1), 8.2, 12.0))
    # The outer stair up the side of the north-east gallery.
    for i in range(5):
        p.append(part(box(20.2, 22.0, 6.0 + i * 1.7, 7.7 + i * 1.7), 0, 6.6 - i * 1.3))
    outline = [(-19.2, -11.5), (-7.8, -11.5), (-7.8, -10.0), (-5.4, -10.0), (-5.4, -17.5), (-0.5, -17.5), (-0.5, -18.8), (8.1, -18.8),
               (8.1, -17.5), (12.9, -17.5), (12.9, -11.3), (34.0, -11.3), (34.0, -12.6), (42.8, -12.6), (42.8, -1.1), (34.0, -1.1),
               (32.1, 0.1), (16.9, 0.1), (16.9, 4.8), (20.2, 4.8), (20.2, 17.4), (7.7, 17.4), (7.7, 15.9), (4.0, 15.9), (4.0, 22.2),
               (-14.6, 22.2), (-14.6, 9.4), (-13.1, 9.4), (-13.1, 7.0), (-19.2, 7.0)]
    mark = ['#####.#####',
            '#.#.#.#.#.#',
            '#####.#####',
            '###########',
            '###########',
            '###########',
            '#.........#',
            '#.........#']
    # From the sculpture lawn, as in the photographs: the two boxes side by side, the lake behind on the right.
    return {'o': [s.ring([(n, e) for e, n in outline])], 'p': p, 'v': 222, 'g': mark}
