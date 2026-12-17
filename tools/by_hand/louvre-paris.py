"""Louvre, Paris (Lescot, Le Vau, Perrault, Visconti and Lefuel, 1546 to 1880; pyramid I. M. Pei, 1989).

OpenStreetMap outlines the palace well, with its six inner courts, but gives it one height of 9.6 m and no pyramid, so
it stood as a low slab. Here the outline is kept (tools/by_hand/mapped/louvre-paris.outline.json) and stands to the
cornice, 22 m; on it the pavilions with their tall roofs, where the photographs show them (views across the Cour
Napoleon and from the Carrousel, Wikimedia Commons); in the court the glass pyramid at its published size, 35.4 m square
and 21.6 m high, and its three small ones. `along` runs from the pyramid east-south-east to the Pavillon de l'Horloge
and the Cour Carree; `out` runs south, to the Denon wing and the Seine. The Cour Napoleon lies between out = -62 and
out = 64.
"""


def draw(h):
    s = h.site(109.6, 48.86100, 2.33584)
    part = h.part
    outline = h.load('louvre-paris.outline.json')
    p = [[outline, 0, 22.0, 0, '', None, 0]]

    def pavilion(a0, a1, o0, o1, wall, top, shape='mansard'):
        p.append(part(s.box(a0, a1, o0, o1), 22.0, top, top - wall, shape))
    # Pavillon de l'Horloge (Sully), at the head of the court: the tallest, under a square dome.
    pavilion(126, 153, -15, 15, 31, 43, 'dome')
    # Richelieu and Denon, facing each other across the pyramid.
    pavilion(-16, 16, -90, -58, 30, 40)
    pavilion(-16, 16, 60, 92, 30, 40)
    # The four at the ends of the court's wings: Turgot and Colbert to the north, Mollien and Daru to the south.
    for a0, a1 in ((-90, -66), (104, 128)):
        pavilion(a0, a1, -88, -60, 27, 36)
        pavilion(a0, a1, 62, 90, 27, 36)
    # Flore on the Seine and Marsan on the rue de Rivoli, at the far ends of the two long wings.
    pavilion(-378, -350, 114, 145, 30, 41)
    pavilion(-348, -324, -181, -149, 30, 41)
    # The gateways through the Seine wing (Lesdiguieres and La Tremoille).
    pavilion(-169, -156, 121, 141, 27, 32, 'hipped')
    pavilion(-123, -110, 121, 141, 27, 32, 'hipped')
    # The Cour Carree: the middles of its north, south and east sides, and its two east corners.
    pavilion(198, 222, -84, -63, 27, 31, 'hipped')
    pavilion(198, 222, 62, 86, 27, 31, 'hipped')
    pavilion(272, 293, -12, 12, 26, 29, 'hipped')
    p.append(part(s.box(272, 293, -84, -62), 22.0, 26.0))
    p.append(part(s.box(272, 293, 64, 86), 22.0, 26.0))
    # The pyramid and its three small ones.
    p.append(part(s.box(-17.7, 17.7, -17.7, 17.7), 0, 21.6, 21.6, 'pyramidal'))
    for a, o in ((0, -42), (0, 42), (42, 0)):
        p.append(part(s.box(a - 4, a + 4, o - 4, o + 4), 0, 4.9, 4.9, 'pyramidal'))
    # Its mark: the palace with the Horloge pavilion, and the pyramid in front.
    mark = ['....###....',
            '#...###...#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.....#.....',
            '....#.#....',
            '...#.#.#...',
            '..#######..']
    # Seen from the Carrousel, looking up the court to the Pavillon de l'Horloge.
    return {'o': outline, 'p': p, 'v': 110, 'g': mark}
