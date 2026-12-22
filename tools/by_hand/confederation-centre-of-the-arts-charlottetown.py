"""Confederation Centre of the Arts, Queen Square, Charlottetown (Affleck, Desbarats, Dimakopoulos, Lebensold & Sise,
1960-64; theatre consultant George Izenour; Wallace sandstone).

One contiguous building on the whole block between Grafton Street (northwest), Queen Street (southwest) and Richmond
Street (southeast), read at street level as separate pavilions in a horseshoe round Memorial Hall, which faces Province
House to the northeast: the art gallery along Grafton Street, the main-stage theatre on Queen Street, the former library
along Richmond Street. Sources: OpenStreetMap (the block outline, way 28325849, and the pavilion outlines, ways
158556710 gallery, 158556714 theatre, 158556719 Richmond Street wing, 158556721 Memorial Hall, used as they are);
Esri aerial imagery (the two offset boxes of the gallery, the low strip on the theatre's southeast side, the grid of
pyramid skylights on Memorial Hall); Wikimedia Commons photographs from the plaza by Province House, from Queen Street
and of the library pavilion and the Memorial Hall entrance. Published: the gallery's three storeys, OpenStreetMap's five
levels on the three big pavilions and two on Memorial Hall. Estimated from the photographs: gallery 13 and 14 m,
theatre 20 m with a plant box to 23 m, the library box 12.5 m, the rest of the Richmond wing 8.5 m, Memorial Hall
5.5 m with skylights to 8 m. `along` runs northeast with Grafton Street from the pin (Memorial Hall's west corner);
`out` runs southeast toward Richmond Street.
"""
# OpenStreetMap outlines, [lon, lat], as fetched on 22 Dec 2026.
BLOCK = [[-63.127783, 46.234458], [-63.126958, 46.233836], [-63.126728, 46.233981], [-63.126011, 46.234436],
         [-63.126257, 46.234621], [-63.126124, 46.234706], [-63.126162, 46.234734], [-63.126185, 46.234764],
         [-63.126219, 46.234778], [-63.126279, 46.234823], [-63.126318, 46.234852], [-63.126487, 46.23498],
         [-63.126703, 46.235143], [-63.127239, 46.234804], [-63.127783, 46.234458]]


def draw(h):
    s = h.site(47)
    part = h.part
    p = []
    # The theatre on Queen Street: a tall sandstone box with a lower lobby strip on its southeast side and a plant box on top.
    p.append(part(s.box(-44.6, -8.8, -23.1, 13.0), 0, 20.0))
    p.append(part(s.box(-44.6, -8.8, 13.0, 20.2), 0, 11.0))
    p.append(part(s.box(-33.0, -19.0, -12.0, 4.0), 20.0, 23.0))
    # The gallery on Grafton Street: two offset boxes with a glazed slot between them.
    p.append(part(s.box(7.1, 27.5, -28.3, -7.2), 0, 13.0))
    p.append(part(s.box(28.5, 50.3, -31.9, -10.9), 0, 14.0))
    p.append(part(s.box(27.5, 28.5, -28.3, -10.9), 0, 12.0))
    # The Richmond Street wing: low offices and studios, and at its east end the old library's box.
    p.append(part(s.ring([(-47.0, 26.8), (-47.0, 43.6), (-8.0, 44.0), (-8.0, 50.8), (17.7, 52.1), (17.8, 43.9),
                          (20.2, 43.9), (20.2, 26.7), (-1.7, 30.1), (-5.1, 26.1)]), 0, 8.5))
    p.append(part(s.box(20.2, 35.4, 26.7, 44.0), 0, 12.5))
    # Memorial Hall between them, its roof a grid of glass pyramids.
    p.append(part(s.box(-2.1, 19.2, -1.5, 19.6), 0, 5.5))
    n, a0, o0, w = 6, -1.6, -1.0, 3.5
    for i in range(n):
        for j in range(n):
            a, o = a0 + i * w, o0 + j * w
            p.append(part(s.box(a + 0.2, a + w - 0.2, o + 0.2, o + w - 0.2), 5.5, 8.0, 2.5, 'pyramidal'))
    # Its mark: the pavilions as seen from Province House, the pyramids low in the middle.
    mark = ['...........',
            '.####......',
            '.####.#####',
            '.####.#####',
            '.####.#####',
            '.####.#.#.#',
            '.##########',
            '.##########',
            '###########']
    # Seen from the plaza by Province House: the camera looks southwest at Memorial Hall, the theatre behind.
    return {'o': [BLOCK], 'p': p, 'v': 227, 'g': mark}
