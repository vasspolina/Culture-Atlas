"""Museo Provincial de Historia, Calle Marti 58, Pinar del Rio: the former seat of the Diputacion Provincial and the
provincial government (1892 to 1959), on the south side of Marti between Recreo and Colon, next door but one to the
Teatro Jose Jacinto Milanes. Two masonry houses built for Dr Agustin Anton after 1883, joined at the back in 1910 to
1913; the cut-stone arcaded front and the Sevillian courtyard date from works of 1927 to 1929. Museum since 1979.

Sources: the record (EcuRed); the Wikimedia Commons photograph "Museo Provincial de Historia.JPG" (Yerandy1990, 2012),
which shows a single tall storey behind a street arcade of round stone arches on square piers with balustrades
between them, a dentilled cornice and a parapet above; OpenStreetMap way 88599059 (tagged "Museo Provincial de
Historia", building=yes, no heights), whose outline is kept as the footprint; and satellite imagery (zoom 20),
rectified into this frame, which lines up with that outline and shows tiled hipped ranges round an open patio
(along 19.4 to 28.4, out 15 to 38), a separately roofed front-left wing, a darker east range, a small pointed roof
standing up at the front of the patio, and a lower annex behind the east range.
Published: the address, the dates, one storey, the arcaded stone front, the patio. Measured from the outline and the
imagery: the 34.9 m front, the 44 m depth, the ranges and the patio. Estimated: the parapet at 8.8 m and the arch
piers at 5.6 m (scaled from the photograph against the doors), nine arcade bays, the eaves at 7.5 m and the roofs
1.8 to 2.5 m high, the patio's pointed roof at 12 m, the annex at 4.5 m.
`along` runs east-south-east along the Marti front (bearing 109.7) and `out` south-south-west into the house, both
from the north-west corner of the front. The pin (along 22, out 25.5) is in the patio.
"""


def draw(h):
    s = h.site(109.7, 22.4151801, -83.6945055)
    part = h.part
    box = s.box
    p = []
    # The street arcade: nine round-arched bays, piers carrying a stone band, cornice and parapet.
    bay = 34.9 / 9
    for i in range(10):
        a = min(max(i * bay - 0.45, 0), 34.0)
        p.append(part(box(a, a + 0.9, 0, 0.9), 0, 5.6))
    p.append(part(box(0, 34.9, 0, 4.0), 5.6, 8.8))
    # The ranges round the patio under tiled hipped roofs.
    p.append(part(box(9.0, 34.9, 4.0, 15.0), 0, 10.0, 2.5, 'hipped'))     # front range
    p.append(part(box(0, 9.0, 4.0, 15.3), 0, 9.6, 2.1, 'hipped'))         # the front-left wing (the old art school)
    p.append(part(box(9.0, 19.4, 15.0, 44.1), 0, 9.8, 2.3, 'hipped'))     # west range
    p.append(part(box(28.4, 34.9, 15.0, 44.1), 0, 9.3, 1.8, 'hipped'))    # east range
    p.append(part(box(19.4, 28.4, 38.0, 44.1), 0, 9.3, 1.8, 'gabled'))    # back range
    # The small pointed roof standing up at the front of the patio.
    p.append(part(box(22.8, 27.6, 10.5, 16.5), 0, 12.0, 3.0, 'pyramidal'))
    # The lower annex behind the east range.
    p.append(part(box(34.9, 42.5, 32.4, 44.1), 0, 4.5))
    # The ground it covers: OpenStreetMap's outline (way 88599059).
    o = [[-83.6945055, 22.4151801], [-83.6941859, 22.4150744], [-83.6942754, 22.4148429], [-83.6942918, 22.4148005],
         [-83.6942231, 22.4147778], [-83.6942614, 22.4146786], [-83.6943868, 22.41472], [-83.6945684, 22.41478],
         [-83.6945366, 22.4148623], [-83.6945088, 22.4149341], [-83.6944741, 22.4150238], [-83.6945556, 22.4150507],
         [-83.6945055, 22.4151801]]
    # Its mark: the long arcaded front, parapet and cornice over a row of arches on piers.
    mark = ['...........',
            '...........',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...........']
    # Seen from Marti, looking south-south-west at the arcade.
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
