"""Lehmbruck Museum, Friedrich-Wilhelm-Strasse 40, Duisburg (Manfred Lehmbruck, 1959 to 1964; extension Manfred
Lehmbruck with Klaus Haensch, 1983 to 1987).

Three parts in the Kantpark. The Great Glass Hall: a long box of glass hung in a white concrete frame, its narrow end to
the forecourt off Friedrich-Wilhelm-Strasse, the entrance up a flight of steps to its left. The Lehmbruck wing: a low
concrete block, sunk into the ground, round a square atrium. The extension: three near-windowless cubes, turned 45
degrees to the first two, round a high inner hall, joined to the glass hall's south end by a glazed bridge.

Sources: the museum's architecture page (layout, the 45-degree turn, three cubes); the photographs on Wikimedia Commons
"Duisburg wilh lehmbruck museum aussen-edit.jpg" and "Lehmbruck-Museum 01/02/03.JPG" (the glass hall's north end and
the wing), "2023-06-08 Immanuel-Kant-Park Duisburg 27.jpg" (from Duesseldorfer Strasse: the hall's south end, the
bridge, the south-west cube and the pyramid skylight behind it) and "Cooper Lightline Duisburg.jpg" (the cubes from
the south); Esri aerial imagery (the hall's four roof bays, the atrium, the grid of roof lights on the south-west cube,
the triangular and pyramid skylights). The plan is OpenStreetMap's outline (way 24937249), which fits the aerial view:
glass hall 18.4 by 61.5 m, wing about 32 by 37 m, south-west cube 21 m square, south-east cube about 30 m square.
No heights are published. Estimated from the photographs and the shadows in the aerial view: the hall's frame 10.5 m
(its 18.4 m end measured against its height in the forecourt view), the wing 4.5 m above the forecourt, the
cubes 10.5 to 11 m, the inner hall 11.5 m.

Frame `s`: origin at the glass hall's north-west corner; `along` runs east-south-east across the forecourt (bearing
100.5), `out` runs south-south-west down the length of the hall. The hall stands at along 0 to 18.4, out 0 to 61.5;
the wing at along 32 to 64, out -19 to 18. Frame `e`, same origin, turned 45 degrees for the extension: `along` runs
north-east (bearing 55.5), `out` south-east.
"""


def draw(h):
    lat, lon = 51.4301108, 6.7655679
    s = h.site(100.5, lat, lon)
    e = h.site(55.5, lat, lon)
    part = h.part
    p = []

    # The Great Glass Hall: the glass box set back inside its frame, the roof slab on the frame, and the frame's
    # columns at each end and at the three bay lines, with the cross beams standing on the roof.
    p.append(part(s.box(0.7, 17.7, 0.7, 60.8), 0, 9.5))
    p.append(part(s.box(0, 18.4, 0, 61.5), 9.5, 10.5))
    for b in (0.0, 15.4, 30.8, 46.1, 61.5):
        o0, o1 = max(0.0, b - 0.5), min(61.5, b + 0.5)
        p.append(part(s.box(0, 0.8, o0, o1), 0, 9.5))
        p.append(part(s.box(17.6, 18.4, o0, o1), 0, 9.5))
        p.append(part(s.box(-0.4, 18.8, o0, o1), 10.5, 11.0))

    # The entrance: a low glass pavilion between the hall and the wing, with the broad flight of steps before it.
    p.append(part(s.box(18.4, 32.1, 9.8, 18.2), 0, 5.0))
    p.append(part(s.box(19.5, 31.0, 4.5, 9.8), 0, 0.9))

    # The Lehmbruck wing: walls set back under a deep roof slab, the slab open over the atrium; a raised roof light.
    a0, a1, o0, o1 = 32.1, 64.0, -19.0, 18.2         # the wing
    ta0, ta1, to0, to1 = 43.3, 54.3, -1.7, 6.7       # the atrium
    for box in ((a0, a1, o0, to0), (a0, a1, to1, o1), (a0, ta0, to0, to1), (ta1, a1, to0, to1)):
        p.append(part(s.box(*box), 3.7, 4.5))
    p.append(part(s.box(a0 + 1.2, a1 - 1.2, o0 + 1.2, to0 - 0.6), 0, 3.7))
    p.append(part(s.box(a0 + 1.2, a1 - 1.2, to1 + 0.6, o1 - 1.2), 0, 3.7))
    p.append(part(s.box(a0 + 1.2, ta0 - 0.6, to0 - 0.6, to1 + 0.6), 0, 3.7))
    p.append(part(s.box(ta1 + 0.6, a1 - 1.2, to0 - 0.6, to1 + 0.6), 0, 3.7))
    p.append(part(s.box(37.6, 44.6, -12.3, -9.9), 4.5, 5.3))

    # The glazed bridge from the hall's south end to the extension, closed and set in below.
    p.append(part(s.box(12.6, 14.6, 61.5, 79.0), 0, 3.0))
    p.append(part(s.box(12.0, 15.2, 61.5, 79.5), 3.0, 7.5))

    # The extension: the south-west cube on Duesseldorfer Strasse, the high inner hall with its triangular skylight,
    # and the south-east cube with its pyramid of glass, its sides stepped where the cubes interlock.
    p.append(part(e.box(-73.5, -52.4, 66.0, 87.5), 0, 10.5))
    p.append(part(e.ring([(-52.4, 66.0), (-44.8, 65.9), (-44.6, 71.7), (-31.5, 84.4), (-31.6, 87.1), (-47.5, 87.1),
                          (-47.5, 92.5), (-52.5, 92.6)]), 0, 11.5))
    p.append(part(e.ring([(-46.1, 77.1), (-35.4, 84.5), (-44.4, 86.2)]), 11.5, 12.3))
    p.append(part(e.box(-44.9, -18.1, 87.1, 116.3), 0, 11.0))
    p.append(part(e.box(-47.6, -44.9, 92.5, 104.3), 0, 11.0))
    p.append(part(e.box(-44.9, -29.8, 116.3, 119.2), 0, 11.0))
    p.append(part(e.box(-18.1, -15.1, 101.7, 116.3), 0, 11.0))
    p.append(part(e.box(-32.3, -27.5, 99.3, 104.1), 11.0, 13.5, 2.5, 'pyramidal'))
    # The glazed corner where the two cubes meet on the south side, lower than both.
    p.append(part(e.box(-52.4, -47.6, 87.5, 92.5), 0, 8.5))

    # The ground the museum covers: OpenStreetMap's outline (way 24937249).
    o = [[6.7660719, 51.4302262], [6.7659916, 51.4299712], [6.7658932, 51.429968], [6.7658044, 51.429995],
         [6.7658264, 51.4300796], [6.7655679, 51.4301108], [6.7653986, 51.4295683], [6.7655826, 51.429545],
         [6.7655635, 51.4294797], [6.7655325, 51.4293766], [6.7652332, 51.429249], [6.7654068, 51.4290894],
         [6.7655321, 51.429142], [6.7656606, 51.4291959], [6.7657009, 51.4291576], [6.765762, 51.4291862],
         [6.7658519, 51.4290963], [6.7658869, 51.4291088], [6.7660079, 51.4290001], [6.7661876, 51.4290783],
         [6.7661622, 51.4290974], [6.766337, 51.4291732], [6.7662182, 51.4292782], [6.7661799, 51.4292668],
         [6.7660666, 51.4293745], [6.7659, 51.4293061], [6.7658826, 51.4293256], [6.7656234, 51.429353],
         [6.7655737, 51.4293955], [6.7655977, 51.4294762], [6.7656176, 51.4295433], [6.7656663, 51.4295383],
         [6.7657075, 51.429674], [6.7657823, 51.42992], [6.7658346, 51.4299139], [6.7663732, 51.4298516],
         [6.7664246, 51.4298452], [6.7665231, 51.4301694], [6.7660719, 51.4302262]]

    # Its mark: the glass hall's end as seen from the forecourt, the frame round the glass, the low entrance to the left.
    mark = ['..#########',
            '..#.#.#.#.#',
            '..#.#.#.#.#',
            '###.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#########',
            '###########']
    # From the forecourt off Friedrich-Wilhelm-Strasse: the camera looks south-south-west at the glass hall's end.
    return {'o': [o], 'p': p, 'v': 190, 'g': mark}
