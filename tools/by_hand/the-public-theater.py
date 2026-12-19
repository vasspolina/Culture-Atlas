"""The Public Theater: the former Astor Library, 425 Lafayette Street, New York (Alexander Saeltzer, south pavilion
1850-53; Griffith Thomas, central pavilion 1856-59; Thomas Stent, north pavilion 1879-81; converted for the theatre by
Giorgio Cavaglieri, 1967-76; restored with a new canopy and stoop by Ennead Architects, 2010-12). The Delacorte Theater
in Central Park is a separate site and is not drawn here.

Sources: OpenStreetMap's footprint (way 247838632, "Public Theater", height 25.6 m), the Wikipedia article on the
Astor Library Building, Commons photographs from the south and the north along Lafayette Street ("Public Theatre Astor
Library Building from south.jpg", "... from north.jpg") and of the entrance ("Public Theater, NYC.jpg"), and Esri
aerial imagery of the roof. Published: the Lafayette Street frontage of three pavilions about 65 ft (20 m) each, fifteen
bays; the south pavilion 65 by 120 ft and about 70 ft (21 m) high; the two outer pavilions three storeys and projecting,
the central one recessed and four storeys, rising about 18 ft (5.5 m) above the rest of the roof. Estimated from the
photographs: the recess (1.2 m), the cornice and balustrade heights, the depth of the fourth storey (to 22 m back), the
canopy (about 6 m up, 4.5 m deep), the skylight monitor on the north roof, and the heights of the plain brick wings at
the south rear and the north end (both about 20 m). The footprint is OpenStreetMap's, which fits the published
frontage (59 m) and the south pavilion's depth (36.5 m).

`along` runs up Lafayette Street from the south front corner to the north; `out` runs away from the street, east-south-
east; the street front is at out = 0. Pavilions: south along 0-19.8, central 19.8-39.5, north 39.5-59.3.
"""


def draw(h):
    s = h.site(32.75, 40.7288411, -73.9921062)
    part = h.part
    box = s.box
    p = []
    SA, SB, CB, NB = 0.0, 19.8, 39.5, 59.3     # pavilion edges along the street
    R = 1.2                                     # how far the central pavilion is recessed
    WALL, CORN, PAR = 19.2, 20.3, 21.3          # top of wall, of cornice, of balustrade (about 70 ft)
    # The main body behind the front, to the rear walls OpenStreetMap maps.
    body = [(SA, R), (NB, R), (NB, 30.2), (51.6, 30.2), (51.6, 36.3), (42.0, 36.3), (42.1, 32.1), (25.3, 32.1),
            (25.3, 36.5), (SA, 36.5)]
    p.append(part(s.ring(body), 0, WALL))
    p.append(part(s.ring([(a, max(o, R + 0.6)) for a, o in body]), WALL, PAR))
    # The two projecting outer pavilions, with their cornices and balustrades.
    for a0, a1 in ((SA, SB), (CB, NB)):
        p.append(part(box(a0, a1, 0, R + 0.5), 0, WALL))
        p.append(part(box(a0 - 0.3, a1 + 0.3, -0.6, R + 0.5), WALL, CORN))
        p.append(part(box(a0, a1, 0, R + 0.5), CORN, PAR))
    # The central pavilion: the brownstone base and two brick storeys under the same cornice line, then its fourth
    # storey, flush with the recessed front, with its own bracketed cornice and balustrade, to 25.6 m.
    p.append(part(box(SB, CB, R - 0.6, 22.0), WALL, CORN))
    p.append(part(box(SB, CB, R, 22.0), CORN, 24.3))
    p.append(part(box(SB - 0.3, CB + 0.3, R - 0.6, 22.3), 24.3, 25.0))
    p.append(part(box(SB, CB, R, 22.0), 25.0, 25.6))
    # Corner urns on the balustrades, where the photographs show them.
    for a, o, z in ((SA + 0.4, 0.4, PAR), (SB - 0.4, 0.4, PAR), (CB + 0.4, 0.4, PAR), (NB - 0.4, 0.4, PAR),
                    (SB + 0.4, R + 0.4, 25.6), (CB - 0.4, R + 0.4, 25.6)):
        p.append(part(s.circle(a, o, 0.35, 8), z, z + 0.8, 0.4, 'dome'))
    # The glazed skylight monitor on the north pavilion's roof.
    p.append(part(box(46.5, 52.5, 7.0, 26.0), PAR - 2.0, PAR + 0.2, 1.6, 'gabled'))
    # The Ennead canopy over the central entrance and the broad stoop beneath it.
    p.append(part(box(SB + 1.2, CB - 1.2, -3.3, R), 5.7, 6.1))
    p.append(part(box(SB + 0.4, CB - 0.4, -2.6, R), 0, 0.9))
    # The plain brick wings: behind a gate at the south end (round to the rear) and at the north end.
    south = [(0.0, 13.4), (-3.0, 13.4), (-3.1, 21.1), (-8.2, 21.1), (-8.4, 43.2), (-8.3, 47.0), (-0.4, 45.7),
             (-0.4, 36.5), (0.0, 36.5)]
    p.append(part(s.ring(south), 0, 20.0))
    p.append(part(s.ring([(59.2, 10.2), (63.3, 10.2), (63.3, 15.8), (64.5, 15.7), (64.4, 18.5), (59.2, 18.5)]), 0, 19.5))
    # The ground the building covers, as OpenStreetMap outlines it.
    outline = [(51.5, 36.3), (43.8, 36.3), (42.0, 36.3), (42.1, 32.1), (25.3, 32.1), (25.3, 36.5), (-0.3, 36.5),
               (-0.4, 39.9), (-0.4, 45.7), (-8.3, 47.0), (-8.4, 43.2), (-8.2, 21.1), (-3.1, 21.1), (-3.0, 13.4),
               (-0.1, 13.4), (0.0, 0.0), (59.3, 0.0), (59.2, 10.2), (63.3, 10.2), (63.3, 15.8), (64.5, 15.7),
               (64.4, 18.5), (59.2, 18.5), (59.2, 30.2), (51.6, 30.2), (51.6, 33.4)]
    # Its mark: the Lafayette Street front, the taller recessed middle over arched windows and the brownstone base.
    mark = ['...#####...',
            '...#.#.#...',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The camera looks east-south-east across Lafayette Street at the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 118, 'g': mark}
