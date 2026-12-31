"""Cappella Sansevero, Naples: a plain chapel hemmed in by taller houses, all its show indoors.

The museum's site says the front on Via Francesco de Sanctis is simple, and an inscription over the door dates Alessandro di
Sangro's chapel to 1613 (read on a photograph of the portal, Flickr). The plan is OpenStreetMap's. The tiled roof over the
nave is traced from the Esri satellite view, moved south 6.5 m and east 1.5 m because tall things lean in that picture.
The front is from two photographs, one up the street (Wikipedia) and one straight up from the door: a front as high as its
cornice, the taller plain wall of the nave with a very low gable close behind it, and to the right, flush with the front, a
plain wing with windows, higher than the cornice and lower than the nave.
No height is published. They are read off those photographs with the door taken as 3.1 m: cornice 11.5 m, wing 15.4 m, nave 19 m
at the sides and 20.5 m at the ridge (the photograph alone gives about 21 at the sides, the satellite view's lean 17 to 21).
The nave's height is the least sure, by two metres either way.
Not seen: the strip along the lane to the west, and how deep the wing is above the ground floor.
`along` runs up the street (east-north-east), `out` runs towards the street; the front is at out = -2.
"""


def draw(h):
    s = h.site(65.9)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The nave under its ridged roof, close behind the street front, which ends at its cornice.
    box(-2.1, 10.1, -22.3, -2.8, 0, 20.5, 1.5, 'gabled')
    box(-2.7, 10.4, -2.8, -2.0, 0, 11.5)
    box(-2.7, -2.1, -22.3, -2.8, 0, 11.5)
    # The wing to the east, flush with the front.
    box(10.4, 20.8, -10.6, -2.0, 0, 15.4)
    outline = s.ring([(-2.7, -2.0), (20.8, -2.0), (20.8, -10.6), (10.7, -10.6), (10.7, -22.4), (-2.7, -22.3)])
    # Its mark: the front with its door and window, the nave's wall above it.
    mark = ['.#######...',
            '.#.....####',
            '#########.#',
            '#...#...#.#',
            '#...#...#.#',
            '#.......#.#',
            '#..###..#.#',
            '#..#.#..#.#',
            '####.######']
    # From the street, looking at the front.
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
