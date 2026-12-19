"""Uzbekistan Art and Culture Development Foundation (ACDF), 1 Taras Shevchenko Street, Mirabad district, Tashkent:
the former Tashkent Realschule (real school), yellow brick, built 1898 to designs by Heintzelmann and Maksimov, later
used by the Central Asian University and the Tashkent Polytechnic, now the foundation's offices.

Which building: the foundation gives its address as 1 Taras Shevchenko Street (acdf.uz, e-flux, afisha.uz); its Google
Arts & Culture map entry has the plus code 874G+P62 (41.30676, 69.27552), which falls on the building OpenStreetMap
maps as 1 Taras Shevchenko Street (way 31963153, three levels, no name). Wikimedia Commons photographs taken there are
titled "Tashkent, Shevchenko 1" and "details of the building of the Tashkent Realschule". The record's pin (41.311,
69.28) is rounded and stands about 600 m north-east of the building, near Amir Temur square.

Sources: the mapped outline; Esri satellite imagery (the I-shaped plan: a long wing on the south-east forecourt, a broad
middle wing and a shorter north-west wing, all under low hipped iron roofs, the south-east wing with solar panels); the
Commons photographs "Ilgarigi Real bilim yurti binosi.jpg" (the entrance: a brick porte-cochere with a balustraded
balcony before a taller middle block with a stepped, crenellated gable and a flagpole, a long two-storey wing to its left
ending in a corner pavilion) and "Tashkent, Shevchenko 1, back facade" (two tall storeys over a raised basement, a
corbelled brick cornice, low roof behind it). Published: the date and architects only. Estimated from the photographs:
basement and two storeys to the cornice at 12.5 m, roofs about 3.5 m (4.5 m over the broad middle wing), corner
pavilions 1 m higher, the entrance block 15 m, its gable stepping to 18 m, the porte-cochere 7.5 m to its balustrade.
Plan positions are the mapped outline's; the pavilions' extents and the entrance's place (where the middle wing meets
the long wing, on the forecourt side) are read from the satellite view.

`along` runs east-north-east (bearing 59.5) with the long south-east wing; `out` runs south-south-east, towards the
forecourt, so the long wing's front is at out = 0 and the north-west wing's back at out = -81.7. The origin is the long
wing's west corner on the forecourt.
"""

EAVE = 12.5
ROOF = 3.5


def draw(h):
    s = h.site(59.5, 41.3060344, 69.2752845)
    part = h.part
    outline = s.ring([
        (0.0, 0.0), (103.3, 0.0), (97.8, -15.2), (59.1, -16.6), (57.1, -70.1), (83.5, -69.6), (80.3, -80.1),
        (25.4, -81.7), (21.3, -71.1), (39.4, -69.9), (37.8, -14.7), (5.4, -15.2)])
    p = []
    # The long south-east wing on the forecourt, between its end pavilions.
    p.append(part(s.ring([(11.0, 0.0), (92.0, 0.0), (92.0, -15.4), (11.0, -15.2)]), 0, EAVE + ROOF, ROOF, 'hipped'))
    # Its west corner pavilion and its east end.
    p.append(part(s.ring([(0.0, 0.0), (11.0, 0.0), (11.0, -15.2), (5.4, -15.2)]), 0, EAVE + 1 + ROOF, ROOF, 'hipped'))
    p.append(part(s.ring([(92.0, 0.0), (103.3, 0.0), (97.8, -15.2), (92.0, -15.4)]), 0, EAVE + 1 + ROOF, ROOF, 'hipped'))
    # The broad middle wing, in two roofs as the satellite view shows.
    p.append(part(s.ring([(38.6, -14.7), (58.3, -16.6), (57.6, -43.0), (39.0, -43.0)]), 0, EAVE + 4.5, 4.5, 'hipped'))
    p.append(part(s.ring([(39.0, -43.0), (57.6, -43.0), (57.1, -70.1), (39.4, -69.9)]), 0, EAVE + 4.5, 4.5, 'hipped'))
    # The north-west wing, with a pavilion at each end.
    p.append(part(s.ring([(33.0, -70.4), (72.0, -69.8), (72.0, -81.0), (33.0, -81.3)]), 0, EAVE + ROOF, ROOF, 'hipped'))
    p.append(part(s.ring([(21.3, -71.1), (33.0, -70.4), (33.0, -81.3), (25.4, -81.7)]), 0, EAVE + 1 + ROOF, ROOF, 'hipped'))
    p.append(part(s.ring([(72.0, -69.8), (83.5, -69.6), (80.3, -80.1), (72.0, -81.0)]), 0, EAVE + 1 + ROOF, ROOF, 'hipped'))
    # The entrance block on the forecourt: a taller middle with a stepped, crenellated gable.
    p.append(part(s.box(43.5, 58.5, -16.0, 1.0), 0, 15.0))
    p.append(part(s.box(46.5, 55.5, -3.0, 1.0), 15.0, 16.5))
    p.append(part(s.box(49.0, 53.0, -2.0, 1.0), 16.5, 18.0))
    # The porte-cochere with its balcony.
    p.append(part(s.box(46.0, 56.0, 1.0, 7.0), 0, 7.5))
    g = [
        '.....#.....',
        '....###....',
        '#..#####..#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '###.#.#.###',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 330, 'g': g}
