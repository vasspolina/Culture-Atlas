"""National Gallery of Armenia, Yerevan: the museum building on the north-east side of Republic Square, which the gallery
shares with the History Museum of Armenia.

The record is an organisation, so the drawing is of its building. The gallery does not have a building of its own. It
holds the upper floors and the tower block of the one museum building on the square (address 1 Aram Street), and the
History Museum has the arcaded lower floors facing the square. No other space in tools/by_hand/ draws this building, and
there is no History Museum record, so the whole building is drawn here once. A later History Museum record should reuse
this file, as musee-des-arts-decoratifs.py reuses the Louvre.

Architects Mark Grigoryan and Eduard Sarapyan. Designed in the 1950s and finished in the 1970s (sources give 1974, 1977
and 1979). Tuff facades. The square front is two storeys of arcade: five arches on each side of a taller central bay
that holds one great entrance arch under a low pediment. Lower, set-back pavilions stand at both ends. A square tower of
gallery floors rises behind the centre, with a stepped hipped top.

Sources: the OpenStreetMap relation 'National Gallery' (2983284, wikidata Q2087788) is the U-shaped range of wings.
The way '1 Aram Street' (1556397989, 8 levels) is the central tower block inside the U. The way '2 Abovyan Street'
(1556397988, 3 levels) is the low north-west pavilion. Together these make one rectangle, and the drawing takes its
positions from them. The heights come from two Wikimedia Commons photographs of the square front: 'National Gallery of
Armenia, NGA.jpg' (frontal, at night) and '2014 Erywań, Narodowa Galeria Armenii i Muzeum Historii Armenii (02).jpg'
(from the west), scaled by people and the arches. No published height or plan figure was found. All the heights are
estimates: arcade wings 16 m, central bay 18 m, end pavilions 12 m, tower 31 m to its cornice and 34 m to its roof
(OpenStreetMap gives the tower 8 levels). The rear wings on Aram Street are not in the photographs; they are given the
arcade wings' height. Two light courts beside the tower (in OpenStreetMap, gaps between the wings) are left open. The pin
falls in the western court, inside the block.

`along` runs south-east along the square front, from its north-west corner. `out` runs square to it, to the square's
side: the front is at out = 0, and the building lies at negative out, back to Aram Street at about -77.
"""


def draw(h):
    part = h.part
    # The frame: the front's north-west corner, in metres from the pin as OpenStreetMap maps it (42.8 m west, 28.9 m south).
    lon, lat = h.site(0).at(-28.9, -42.8)   # bearing 0: along is north, out is east
    s = h.site(132.5, lat, lon)
    p = []
    # The square front: the arcaded range, with the taller central bay of the entrance arch.
    p.append(part(s.box(0, 24.5, -21.6, 0), 0, 16.0))
    p.append(part(s.box(47.9, 72.4, -21.6, 0), 0, 16.0))
    p.append(part(s.box(24.5, 47.9, -21.6, 0), 0, 18.0, 1.5, 'gabled'))
    # A parapet band along the arcades' cornice.
    p.append(part(s.box(0, 72.4, -1.2, 0), 16.0, 16.8))
    # The end pavilions, lower and set back: north-west on Abovyan Street, south-east toward the government building.
    p.append(part(s.ring([(-0.1, -8.7), (-14.6, -8.7), (-14.3, -20.4), (-14.1, -29.4), (-18.7, -29.3), (-19.1, -41.7),
                          (-19.6, -55.7), (-14.2, -55.8), (-14.3, -75.6), (-2.3, -76.7), (-2.3, -60.0), (4.5, -60.0),
                          (5.0, -21.6), (-0.4, -21.6)]), 0, 12.0))
    p.append(part(s.box(72.4, 85.7, -26.2, -9.4), 0, 12.0))
    # The side and rear wings round the tower: the south-east wing, the rear wing on Aram Street.
    p.append(part(s.ring([(71.1, -21.5), (72.4, -21.5), (72.4, -26.2), (90.6, -26.2), (90.6, -57.5), (93.9, -57.5),
                          (93.8, -75.8), (-2.3, -76.7), (-2.3, -60.0), (70.8, -59.8)]), 0, 16.0))
    # The north-west wing between the pavilion and the western court.
    p.append(part(s.box(-0.4, 5.0, -60.0, -21.6), 0, 16.0))
    # The tower of gallery floors behind the centre: a base block filling the space between the courts, then the tower
    # with its windows, an attic, and a low stepped hipped top.
    p.append(part(s.box(19.2, 57.6, -59.9, -21.6), 0, 19.5))
    p.append(part(s.box(22.5, 54.3, -56.6, -24.9), 19.5, 28.5))
    p.append(part(s.box(22.0, 54.8, -57.1, -24.4), 28.5, 29.3))
    p.append(part(s.box(23.0, 53.8, -56.1, -25.4), 29.3, 31.5))
    p.append(part(s.box(23.0, 53.8, -56.1, -25.4), 31.5, 34.0, 2.5, 'hipped'))
    # The ground it covers: the U of wings, the tower and the north-west pavilion, as OpenStreetMap outlines them.
    o = s.ring([(0, 0), (72.4, 0), (72.4, -9.4), (85.7, -9.4), (85.7, -26.2), (90.6, -26.2), (90.6, -57.5), (93.9, -57.5),
                (93.8, -75.8), (-2.3, -76.7), (-14.3, -75.6), (-14.2, -55.8), (-19.6, -55.7), (-19.1, -41.7), (-18.7, -29.3),
                (-14.1, -29.4), (-14.3, -20.4), (-14.6, -8.7), (-0.1, -8.7)])
    # Its mark: the square front, the tower over the centre, the arcade and the great arch.
    mark = ['...#####...',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Republic Square: the front faces south-west, so the camera looks north-east.
    return {'o': [o], 'p': p, 'v': 42, 'g': mark}
