"""Shakespeare Theatre Company: Sidney Harman Hall, 610 F Street NW, Washington (theatre Diamond and Schmitt, Toronto;
office building Paul Beckmann of SmithGroup, Washington; opened 1 October 2007).

The company plays at Harman Hall and at the Klein Theatre (450 7th Street NW, in the Lansburgh building); the record's
pin and address are Harman Hall, so that is the building drawn. The hall fills the first five and a half floors of an
eleven-storey office building (published: Diamond and Schmitt project page, Architect magazine); the offices sit over
it, and from F Street it reads as one box with a three-storey glass bay that projects eight feet (2.4 m, published)
over the sidewalk above the entrance canopy.

OpenStreetMap maps the building (way 48041277, named Shakespeare Theatre Company) with an outline that matches the
block: about 33 m on F Street and 48 m deep, with a wing behind the small older building on the corner (600 F Street,
not drawn here). Its height tag, 39.87 m, is the same figure given to its neighbours. Sources: that outline; the
architects' section and street photographs (dsai.ca); the Commons photograph of the F Street front; Esri aerial
imagery for the roof. Estimates, scaled from the section with the mapped depth: the roof at 37.5 m (office floors about
3.5 m), the top two floors set back about 1.2 m on F Street, and a penthouse about 24 m deep and 5.5 m high (its width
and position across the roof are estimated from the aerial). The bay's width (27 m) and its base and top (4.5 m and
17.5 m) are estimated from the photographs.

`along` runs east along F Street from the pin; `out` runs south, into the block. The F Street front is at out = -16.6.
"""

OUTLINE = [[-77.0201931, 38.8972176], [-77.0201709, 38.8972177], [-77.0201704, 38.8969393], [-77.0200807, 38.8969395],
           [-77.0200804, 38.8969096], [-77.0200695, 38.8969096], [-77.0200706, 38.8967966], [-77.0201031, 38.8967967],
           [-77.0205069, 38.8967965], [-77.020558, 38.8967965], [-77.020553, 38.8972297], [-77.0202716, 38.8972285],
           [-77.0201933, 38.8972282], [-77.0201931, 38.8972176]]


def draw(h):
    s = h.site(90, 38.89708, -77.02036)
    part = h.part
    front = -16.6
    p = []
    # The office building behind its F Street face, to the roof: the mapped ring with the front pulled back 1.2 m,
    # since the top two floors step back there.
    back = s.ring([(14.5, -15.4), (16.4, -15.3), (16.4, 15.7), (24.2, 15.6), (24.2, 19.0), (25.2, 19.0), (25.1, 31.5),
                   (-17.2, 31.6), (-16.9, -15.4)])
    p.append(part(back, 0, 37.5))
    # The strip of the F Street face below the setback.
    p.append(part(s.box(-16.9, 14.5, front, -15.4), 0, 30.5))
    # The glass bay over the sidewalk, three storeys above the entrance canopy.
    p.append(part(s.box(-14.0, 13.0, front - 2.4, front), 4.5, 17.5))
    # The canopy over the doors, under the bay.
    p.append(part(s.box(-14.5, 13.5, front - 2.0, front), 4.0, 4.5))
    # Penthouse on the roof.
    p.append(part(s.box(-8.0, 12.0, -1.1, 23.4), 37.5, 43.0))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 180,
        'g': [
            '....###....',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '#.........#',
            '#.........#',
            '###########',
            '.#.#...#.#.',
            '.#########.',
        ],
    }
