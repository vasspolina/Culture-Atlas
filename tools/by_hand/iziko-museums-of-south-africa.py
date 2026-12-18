"""Iziko South African Museum, 25 Queen Victoria Street, Company's Garden, Cape Town (the museum moved into the building
in 1897; the planetarium at its north corner is usually dated 1987, and a brutalist courtyard building of the early
1980s stands behind; the sources read do not name the architects).

The record is the umbrella body, Iziko Museums of South Africa, but its address, its alias and its pin (an OpenStreetMap
name lookup) are those of the South African Museum, so that is the building drawn here. The Iziko South African National
Gallery, 190 m to the east, has its own record and drawing.

There was no mapped file. The outline is OpenStreetMap's way 24010045, "Iziko South African Museum", written out below
in metres; the separate unnamed block behind it (way 1006302781) is left out. Its massing comes from Esri World Imagery
seen straight down (roofs measured on it in the frame below, to about half a metre) and from photographs on Wikimedia
Commons: the garden front ("Iziko_South_African_Museum.JPG", "Iziko_South_Africa_Museum.JPG", "South_African_Museum.JPG"),
an early postcard of the front and its long side ("South_African_Museum_postcard.jpg"), and the planetarium and the
block beside it seen from Queen Victoria Street ("South_African_Museum_&_Planeterium.JPG").
To the garden: the 1897 range of two tall storeys, seven bays each side of a projecting centre of three, under a hipped
slate roof with a long skylight along its ridge; in the centre an arcaded porch with a balcony over it and, above the
cornice, an attic with three arched windows under a small square roof with cresting. Behind it a hipped wing runs back
from the centre (the T's stem), with a smaller square hipped roof beside its end. On the north corner, the planetarium:
a copper dome on a drum, over a flat-roofed base; behind it along Queen Victoria Street a concrete block of three storeys.
At the back the large flat-roofed courtyard building and lower service ranges; on the south-east a later flat range.
Published: none of the heights. Estimated from the photographs, scaled by the front's measured width (48.5 m): front
range cornice 14.5 m and roof to 19.5 m, centre to 15.5 m, attic to 19.5 m with its roof to 21.5 m, porch 6.5 m;
planetarium drum to 10.5 m and dome to 19 m (dome 17.8 m across, measured); the rear and side blocks 10 to 16 m,
guessed (they do not show above the front range from the garden).
`along` runs south-east along the garden front (from the planetarium towards the garden's lawns); `out` runs
south-west, from the garden front into the building. The front is at out = 0, the porch at out = -3.6; the old range
runs from along = 0.4 to 48.9, its axis at along = 24.2.
"""

# OpenStreetMap's outline (way 24010045), as (along, out) in metres from the frame below.
OUTER = [(-6.6, 1.1), (-6.5, -0.7), (0.4, -0.8), (0.4, 0.7), (18.7, 0.4), (18.7, -0.7), (19.3, -0.7), (19.2, -3.5),
         (24.3, -3.6), (29.2, -3.6), (29.2, -0.9), (30.0, -0.9), (30.0, 0.2), (48.9, -0.1), (49.2, 13.4), (55.1, 13.3),
         (55.7, 42.1), (55.0, 42.1), (55.0, 43.3), (55.9, 44.1), (55.9, 44.7), (54.5, 46.2), (55.0, 70.5), (54.4, 70.5),
         (59.5, 75.3), (59.5, 76.1), (57.7, 76.1), (10.9, 76.9), (10.9, 77.2), (-4.1, 77.5), (-4.1, 77.8), (-10.2, 77.9),
         (-13.0, 77.9), (-15.0, 76.3), (-15.1, 73.5), (-19.8, 73.5), (-20.9, 21.3), (-19.9, 20.0), (-19.2, 19.9),
         (-20.1, 18.5), (-20.8, 19.0), (-21.0, 11.9), (-21.6, 8.6), (-21.2, 5.5), (-19.6, 2.6), (-18.5, 1.4),
         (-15.9, -0.2), (-13.1, -0.9), (-10.5, -0.7)]


def draw(h):
    # The frame's origin is the north corner of the 1897 range (on the garden front, where the planetarium meets it).
    s = h.site(132.5, -33.928526, 18.415106)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The 1897 range on the garden front: two storeys under a hipped slate roof (its ridge is a long flat skylight).
    block(0.4, 48.9, 0.2, 15.0, 19.5, 5.0, 'hipped')
    # Its projecting centre of three bays, the arcaded porch in front of it, and the attic over the cornice with its
    # small square roof.
    block(19.3, 29.2, -0.9, 6.0, 15.5)
    block(19.3, 29.2, -3.6, -0.9, 6.5)
    block(21.0, 27.4, 2.0, 7.5, 19.5, base=15.5)
    block(21.4, 27.0, 2.4, 7.1, 21.5, 2.0, 'pyramidal', base=19.5)
    # The wing running back from the centre, and the smaller square hipped roof beside its end (a pyramid skylight on top).
    block(16.0, 34.0, 15.0, 33.5, 19.0, 4.5, 'hipped')
    block(0.4, 16.0, 32.5, 45.5, 17.0, 4.0, 'hipped')
    # The flat-roofed blocks filling the courts between them.
    block(0.4, 16.0, 15.0, 32.5, 14.0)
    block(34.0, 42.0, 15.0, 33.5, 12.0)
    block(16.0, 42.0, 33.5, 46.5, 12.0)
    # The later range on the south-east, with its low-pitched roof.
    block(42.0, 55.5, 13.4, 43.0, 13.0, 1.5, 'gabled')
    # The planetarium: a flat-roofed base, the drum, and the copper dome.
    block(-20.9, 0.4, 0.5, 21.0, 8.0)
    p.append(part(s.circle(-12.0, 9.0, 10.0), 8.0, 10.5))
    p.append(part(s.circle(-12.0, 9.0, 8.9), 10.5, 19.0, 8.5, 'dome'))
    # Along Queen Victoria Street, behind the planetarium: the concrete block of three storeys and its neighbour under
    # a metal roof; the low link between them and the old building.
    block(-20.9, -12.0, 21.0, 48.0, 13.0)
    block(-12.0, -5.0, 27.0, 45.5, 12.0)
    block(-12.0, 0.4, 21.0, 27.0, 9.0)
    block(-5.0, 0.4, 27.0, 47.5, 10.0)
    # The courtyard building at the back, flat-roofed, with its raised middle band.
    block(0.4, 49.0, 47.5, 73.0, 15.0)
    block(0.4, 49.0, 57.0, 64.0, 16.5, base=15.0)
    # The service ranges round it: on the south-east, on the north-west, and along the back.
    block(49.0, 55.0, 43.0, 70.5, 12.0)
    block(-20.0, -11.0, 48.0, 73.5, 12.0)
    block(-11.0, 0.4, 47.5, 73.5, 10.0)
    block(-15.0, 57.7, 73.0, 76.5, 6.0)

    o = [s.ring(OUTER)]
    # Its mark: the garden front, the attic with its arched windows over the centre, the slate roof, the arcaded porch.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.##...##.#',
            '###########']
    # Seen from the paved circle at the top of the Company's Garden: the camera looks south-west at the 1897 front.
    return {'o': o, 'p': p, 'v': 222, 'g': mark}
