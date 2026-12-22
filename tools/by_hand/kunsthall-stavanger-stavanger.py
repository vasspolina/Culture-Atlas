"""Kunsthall Stavanger, Madlaveien 33, Eiganes, Stavanger: the hall of Stavanger Kunstforening (architect Erik Erga,
neoclassical; opened by King Haakon VII in 1925 for the city's 800th anniversary), extended in 1965 by Toralf Kaada.

The record is an organisation (the art association, a kunsthall since 2013), but it has a building of its own and
has used it since 1925, so that building is drawn. The enamel plaque on the wall gives the 1925 date, Erga, the
neoclassical style and Kaada's 1965 extension. The prompt's "1931" is not supported by any source seen.

Sources: OpenStreetMap way 46623354 "Kunsthall Stavanger" (amenity arts_centre, building civic, cadastre building
4542436), outline only, no heights. Its outline is taken as it is. Photographs seen: the kunsthall's own exterior set
(2020-04 "exteriors" HI-03, HI-04, HI-09, HI-10 on kunsthallstavanger.no/en/about-us/building): the front square on
from Madlaveien, the front and west side from the south-west, the 1965 entrance (white brick, glass wall, flat timber
roof with a raised light box), and the cupola. What they show: a square hall of pink-rendered brick on a granite
plinth, with a low tiled lean-to roof running round a recessed clerestory storey of windows, a low tiled roof over
that with a flat top, a green copper cupola with louvred arched openings on the ridge, and a granite portico of three
arches with a flight of steps in the middle of the street front.

Published: nothing in metres. Estimated, from the square-on front photograph scaled to the outline's 29.4 m front:
plinth 1.3 m, wall to the lower cornice 5.8 m, lower roof to 7.0 m, clerestory set back about 1.9 m with its eaves at
8.6 m, upper roof to about 11.6 m, cupola from the roof to about 16 m, finial to about 17.5 m; the portico 8.9 m wide,
6.6 m high. The cadastre outline has a low wing at each back corner: the west one is Kaada's 1965 entrance (seen,
drawn 4.6 m with its light box); the east one is not in any photograph seen and is drawn as a plain 4.5 m block.

Frame: h.site(67.5) at the pin: `along` runs east-north-east with the Madlaveien front, `out` runs south-south-east
toward the street, in metres. The front faces out +; the camera looks north-north-west at it.
"""


def draw(h):
    s = h.site(67.5)
    P = h.part
    p = []
    # main hall: brick walls on the plinth, low lean-to roof round the clerestory
    p.append(P(s.box(-11.6, 17.8, -11.9, 15.3), 0, 7.0, 1.2, 'hipped'))
    # clerestory storey, set back, with its low flat-topped roof
    p.append(P(s.box(-9.7, 15.9, -10.0, 13.4), 5.8, 11.6, 3.0, 'mansard'))
    # granite portico of three arches, a little proud of the front, and the steps
    p.append(P(s.box(-1.3, 7.5, 15.3, 15.9), 0, 6.6))
    p.append(P(s.box(-0.8, 7.0, 15.9, 18.6), 0, 1.0))
    # cupola on the ridge: plinth, louvred shaft, cornice, cap, finial
    c = (3.1, 1.7)
    p.append(P(s.box(c[0] - 1.2, c[0] + 1.2, c[1] - 1.2, c[1] + 1.2), 11.0, 12.6))
    p.append(P(s.box(c[0] - 0.85, c[0] + 0.85, c[1] - 0.85, c[1] + 0.85), 12.6, 15.2))
    p.append(P(s.box(c[0] - 1.1, c[0] + 1.1, c[1] - 1.1, c[1] + 1.1), 15.2, 16.1, 0.6, 'pyramidal'))
    p.append(P(s.box(c[0] - 0.1, c[0] + 0.1, c[1] - 0.1, c[1] + 0.1), 16.1, 17.5))
    # 1965 entrance wing (Toralf Kaada) at the west back corner, and its raised light box
    p.append(P(s.box(-17.8, -11.6, -11.8, -0.3), 0, 4.6))
    p.append(P(s.box(-16.6, -11.6, -9.5, -3.0), 4.6, 5.6))
    # low wing at the east back corner (cadastre outline only)
    p.append(P(s.box(17.8, 23.8, -11.9, -0.4), 0, 4.5))
    o = [s.ring([(17.8, 15.3), (17.7, -0.4), (23.8, -0.4), (23.8, -11.9), (-17.8, -11.8), (-17.8, -0.3),
                 (-11.6, -0.3), (-11.6, 15.3)])]
    mark = [
        '.....#.....',
        '.....#.....',
        '....###....',
        '..#######..',
        '.#########.',
        '.#.#.#.#.#.',
        '###########',
        '###.#.#.###',
        '###.#.#.###',
        '###########',
    ]
    return {'o': o, 'p': p, 'v': 337.5, 'g': mark}
