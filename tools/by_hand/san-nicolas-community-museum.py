"""San Nicolas Community Museum, Aruba: the Nicolaas Store of 1940, a yellow corner building of two storeys under
two low hipped roofs of red sheet, restored by the Monumentenfonds Aruba; the museum has been in it since 2018.

The plan is OpenStreetMap's two footprints at Zeppenfeldstraat 27 read as one building (way 639938564, "Nicolas
store/ Kulture Cafe", and the unnamed way 639938565 behind it): Esri's aerial picture shows one red roof over both,
and the photographs show the east side as one wall of five windows with a pilaster after the second, so the front
block is two windows deep and the back one three. The front, four windows wide with the name NICOLAAS STORE
across it, faces the square to the south (photographs from aruba.com, monumentenfondsaruba.org, wheninaruba.com,
nl.wikipedia "Gemeenschapsmuseum San Nicolas"). No height is published: the eaves (7.6 m) are read from the ground
floor doors, taken as 2.7 m, in two photographs of the front; the roofs rise about 1.6 m. Good to about 1 m.
The east wall is drawn flush, where the two mapped footprints differ by a metre.

`along` runs east along the front, `out` runs south towards the square; zero is the pin.
"""


def draw(h):
    s = h.site(90, 12.434652, -69.909248)
    front = s.box(-8.4, 4.3, -1.0, 5.1)
    back = s.box(-7.0, 4.3, -6.8, -1.0)
    outline = s.ring([(-8.4, 5.1), (4.3, 5.1), (4.3, -6.8), (-7.0, -6.8), (-7.0, -1.0), (-8.4, -1.0)])
    return {
        'o': [outline],
        'p': [h.part(front, 0, 9.2, 1.6, 'hipped'), h.part(back, 0, 9.2, 1.6, 'hipped')],
        'v': 335,
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
        ],
    }
