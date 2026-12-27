"""Kawamura Memorial DIC Museum of Art, Sakura (Ichiro Ebihara, 1990; closed since March 2025; the building stands).

Two round stone towers under copper cones that run into each other, the entrance beside them, a long barrel-roofed hall
by the lawn, and the galleries behind, one block with a row of roof lights. The plan is OpenStreetMap's outline (way
752125660) with the roofs read off Esri World Imagery; the towers are set 3 m back towards the entrance from where that
picture shows their roofs, because it leans. Four photographs on Flickr and one on the museum's site show the towers,
entrance and hall. Estimated: every height. The towers' are scaled from their width in the photographs (eaves 11.5 m,
cones to 14.6), the hall's from the towers; those of the gallery blocks behind, which only the aerial shows, are guesses.

`along` runs with the long hall (bearing 110), `out` runs towards the lawn and the pond; both from the record's pin.
"""


def draw(h):
    s = h.site(110, 35.655445, 140.222947)
    b, part = s.box, h.part
    p = []
    # The two towers: stone drums, eaves, cones; and the stone that joins them.
    for a, o in ((20.8, 15.4), (28.4, 16)):
        p.append(part(s.circle(a, o, 5.6), 0, 11.2))
        p.append(part(s.circle(a, o, 6.3), 11.2, 14.6, 3, 'cone'))
    p.append(part(b(20.8, 28.4, 11.4, 20.2), 0, 11.2))
    p.append(part(b(20.8, 28.4, 11, 20.6), 11.2, 11.7))
    # The entrance: a low wing under a curved copper roof.
    p.append(part(b(31.5, 38.5, 9.5, 17), 0, 4.4, 1.2, 'round'))
    p.append(part(b(28.5, 33.6, -16.8, 10), 0, 4.2))
    # The hall behind the towers.
    p.append(part(b(18.4, 28.8, -20, 11), 0, 8.4))
    # The long hall by the lawn: a barrel roof on low walls, and the small room at its west end.
    p.append(part(s.ring([(-31.8, 22.3), (18.4, 21.6), (21.4, 35.8), (-31.2, 37.6)]), 0, 5.6, 2.8, 'round'))
    p.append(part(b(-37.5, -25.5, 33.5, 42.5), 0, 3.2))
    p.append(part(b(-16.6, -11, 10, 22.2), 0, 3.6))
    p.append(part(b(9.6, 18, 20.4, 24.4), 0, 3.2))
    # The gallery block with its row of roof lights.
    p.append(part(b(-19.4, 10.4, -9.4, 11), 0, 9))
    for i in range(5):
        a = -18.2 + 5.75 * i
        p.append(part(b(a, a + 3.6, -7, 7), 9, 10.4))
    p.append(part(b(10.4, 18.4, -9.4, 6), 0, 9.6))
    # The blocks behind, stepped, the largest with six square roof lights.
    p.append(part(b(-1.2, 14.4, -26.8, -9.4), 0, 9.6))
    p.append(part(b(-2, 4.6, -15, -9.4), 0, 10.4))
    p.append(part(b(14.4, 18.4, -27, -9.4), 0, 8.4))
    p.append(part(b(8, 18.4, -36, -26.8), 0, 9))
    p.append(part(b(-1.1, 16.6, -44.2, -34.6), 0, 10.4))
    p.append(part(s.ring([(16.6, -44.4), (44.8, -44.7), (45.1, -16.9), (28.8, -17), (18.4, -20), (16.6, -20)]), 0, 11))
    for a in (22, 29.4):
        for o in (-39, -31.6, -24.4):
            p.append(part(b(a, a + 2.2, o, o + 2.2), 11, 11.8))
    # The low house to the west.
    p.append(part(s.ring([(-46.3, 7), (-26, 6.4), (-25.7, 18.7), (-45.8, 19.5)]), 0, 4.4, 1.4, 'hipped'))
    p.append(part(b(-40, -30.8, -.4, 7), 0, 5))
    outline = [s.ring([(-40, -.2), (-30.9, -.6), (-30.7, 4.3), (-19.4, 3.8), (-19.4, -8.9), (-1, -9.7), (-1.2, -26.8), (9, -27.2),
                       (7.2, -32.3), (-1, -35.1), (-1.1, -44.2), (44.8, -44.7), (45.1, -16.9), (33.6, -16.8), (33.6, 9.5), (38.5, 9.5),
                       (38.5, 17), (33.9, 17), (33.9, 21.3), (17.5, 21.5), (21.4, 35.8), (-31.2, 37.6), (-31.8, 22.3), (-16.6, 22),
                       (-16.7, 11.5), (-25.9, 11.8), (-25.7, 18.7), (-45.8, 19.5), (-46.3, 7), (-39.7, 6.7)])]
    # From the lawn: the two cones, the nearer tower in front, the low entrance at the right.
    mark = ['.....#.....',
            '..#.###....',
            '.########..',
            '###########',
            '...........',
            '.###.####..',
            '.###.####..',
            '.###.####..',
            '.###.####.#',
            '.###.####.#']
    return {'o': outline, 'p': p, 'v': 335, 'g': mark}
