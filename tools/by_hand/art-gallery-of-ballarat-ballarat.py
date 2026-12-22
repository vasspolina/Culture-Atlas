"""Art Gallery of Ballarat, 40 Lydiard Street North, Ballarat (Tappin, Gilbert and Dennehy, built 1887 to 1890;
extended in 1927, 1987 and 2001, restored 2009 and 2022).

The gallery is known from Lydiard Street: a narrow two-storey Renaissance Revival front, rendered and painted ochre on
rusticated bluestone piers, three bays wide, with a pediment over the middle bay, a balustraded parapet, and two small
pavilions with pyramidal roofs standing out over the footpath at ground level. South of it a plain red-brick wall of
the same height carries the painted name; the galleries run back behind both. Sources: the Wikipedia article (firm,
dates, two storeys, bluestone and render, the twin pyramidal pavilions) and the Wikimedia Commons photograph
"Ballarat_fine_art_gallery.jpg" (front, from the south-west); the outline is OpenStreetMap's way 42180358
("Ballarat Fine Art Gallery", 37 m along the street, 35 m deep), which is a simple quadrilateral and is kept as it is.
No aerial or rear view was seen, so the rear is drawn plainly.

Published: two storeys; nothing else in figures. Estimated from the photograph (scaled by the doors and windows): the
rendered front 13 m wide, cornice 13.3 m, parapet 14.6 m, pediment apex 15.4 m; the pavilions about 5.5 m wide, 3.5 m
deep, eaves 4.8 m and tops 6.8 m; the brick block 13 m; the galleries behind 11 m with roof lights to 13 m.

`along` runs north-north-east (bearing 8) up Lydiard Street North, `out` runs east, away from the street: the street
front is at out = -17.4 and the rendered front holds along = 5.6 to 18.6, the brick block along = -18.5 to 5.6. The
origin is the pin, which stands on the building.
"""

FRONT = -17.4


def draw(h):
    s = h.site(8, -37.560452, 143.858403)
    part = h.part
    outline = s.ring([(-18.5, -17.4), (18.6, -17.3), (18.5, 17.5), (-18.6, 17.4)])
    p = []
    # The galleries behind, on the whole outline, with two long roof lights.
    p.append(part(outline, 0, 11.0))
    p.append(part(s.box(-14, 14, -2, 2.5), 11.0, 13.0, 2.0, 'gabled'))
    p.append(part(s.box(-14, 14, 7, 11.5), 11.0, 13.0, 2.0, 'gabled'))
    # The 1887 front range: two storeys to the cornice, the parapet, its end and middle blocks.
    p.append(part(s.box(5.6, 18.6, FRONT, -9), 0, 13.3))
    p.append(part(s.box(5.6, 18.6, FRONT, -16.2), 13.3, 14.6))
    p.append(part(s.box(5.6, 7.4, FRONT, -16.2), 14.6, 15.2))
    p.append(part(s.box(16.8, 18.6, FRONT, -16.2), 14.6, 15.2))
    # The pediment over the middle bay, its gable facing the street.
    p.append(part(s.box(9.3, 14.9, FRONT - 0.2, -11), 13.0, 15.4, 2.4, 'gabled'))
    # The brick block south of it, to about the cornice.
    p.append(part(s.box(-18.5, 5.6, FRONT, -6), 0, 13.0))
    # The two pavilions over the footpath, with pyramidal roofs.
    for c in (18.6, 11.8):
        p.append(part(s.box(c - 2.7, c + 2.7, FRONT - 3.5, FRONT), 0, 6.8, 2.0, 'pyramidal'))
    return {
        'o': [outline],
        'p': p,
        'v': 98,
        'g': [
            '.....#.....',
            '...#####...',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '..#....#...',
            '.###..###..',
            '.#.#..#.#..',
            '.#.#..#.#..',
        ],
    }
