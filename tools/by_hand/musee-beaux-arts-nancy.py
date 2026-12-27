"""Musee des Beaux-Arts, 3 place Stanislas, Nancy: three buildings of three periods (the museum's own sheet on its architecture).

On the square, the pavilion Emmanuel Here designed in 1755 for the Duke of Lorraine, three storeys under a balustrade with
statues and urns; behind it the gallery wing by the brothers Andre, opened in 1936 on the ruins of a theatre; along the
garden, the long low wing by Laurent Beaudouin's office, 1999, its stone front hung like a veil over a glazed ground floor.

Measured: every roof height from the national lidar survey (IGN LiDAR HD, height above ground); outline from OpenStreetMap,
which agrees with the lidar and the air photograph. Seen in photographs: the front on the square and its garden side
(Flickr), the garden front of the new wing (Arquitectura Viva), all roofs from above (IGN), and the museum's own sketch
marking which roofs are its own. Estimated: the underside of the hanging front (4.4 m), the size of the four small granite
rooms under it, the glass roof on the 1936 wing (the lidar passes through it), the height of the statues.

`along` runs north-north-west with the front on the square (bearing 335), `out` east-north-east, to the square.
"""


def draw(h):
    s = h.site(335, 48.69365, 6.18235)
    part, box = h.part, s.box
    p = []
    # The pavilion on the square: walls, balustrade, hipped roof behind it.
    p.append(part(box(-32.9, -3.7, -17.6, -2.2), 0, 16.2))
    p.append(part(box(-32.9, -3.7, -3.0, -2.2), 16.2, 17.5))
    p.append(part(box(-32.9, -32.1, -17.6, -3.0), 16.2, 17.5))
    p.append(part(box(-4.5, -3.7, -17.6, -3.0), 16.2, 17.5))
    p.append(part(box(-32.1, -4.5, -17.6, -3.0), 16.2, 19.8, 3.0, 'hipped'))
    # The statues and urns on the balustrade.
    for i in range(8):
        p.append(part(s.circle(-32.2 + 4.0 * i, -2.7, .45, 8), 17.5, 19.1))
    for o in (-7.5, -12.3, -17):
        p.append(part(s.circle(-4.2, o, .45, 8), 17.5, 19.1))
    # The gallery wing of 1936 and the glass roof along it; its far end stands higher.
    p.append(part(box(-21.7, -7.9, -48.5, -17.6), 0, 15.2))
    p.append(part(box(-21.0, -7.6, -57.2, -48.5), 0, 17.3))
    p.append(part(box(-18.2, -12.0, -48.4, -22.5), 15.2, 16.4, 1.2, 'gabled'))
    # The wing of 1999: the body, set back behind glass on the garden side, and the stone front hanging before it.
    p.append(part(box(-7.9, 26.5, -50, -35.6), 0, 12.0))
    p.append(part(box(-7.9, 26.5, -35.6, -31.8), 4.4, 12.0))
    for a in (-5, 3.3, 11.6, 19.9):
        p.append(part(box(a, a + 2.6, -34.8, -31.6), 0, 3.1))
    p.append(part(box(-7.9, 25, -43.6, -39.8), 12.0, 14.2))
    p.append(part(box(-7.6, -2.5, -56.5, -50), 0, 14.0))
    p.append(part(s.ring([(-2.5, -59.8), (11.1, -58.9), (26.9, -57.5), (36.7, -56.5), (45, -55.8), (45, -50), (-2.5, -50)]), 0, 9.8))
    p.append(part(s.ring([(45, -55.8), (51.3, -55.3), (50.8, -50), (45, -50)]), 0, 7))
    p.append(part(box(26.5, 28.6, -50, -35.2), 0, 11.8))
    p.append(part(s.ring([(28.6, -50), (51.6, -50), (51.6, -43.5), (51.1, -32.4), (33.1, -32.4), (33.1, -35.2), (28.6, -35.2)]), 0, 12.0))
    # The box at the north end of the garden and the low link to it.
    p.append(part(s.ring([(33.1, -32.4), (51.1, -32.4), (50.9, -27.4), (36.5, -27.4), (36.5, -16.6), (33.0, -16.6)]), 0, 3.7))
    p.append(part(box(36.5, 50.7, -27.4, -16.6), 0, 12.3))

    outline = s.ring([(-32.9, -2.2), (-3.7, -2.2), (-3.7, -17.6), (-7.9, -17.6), (-7.9, -31.8), (26.5, -31.8), (26.5, -35.2), (33.1, -35.2), (33.0, -16.6),
                      (50.7, -16.6), (51.6, -43.5), (51.3, -55.3), (26.9, -57.5), (-2.5, -59.8), (-2.5, -56.5), (-21.0, -57.2), (-21.7, -17.6), (-32.9, -17.6)])
    # The front on the square: statues on the balustrade, two rows of windows, arches at the foot.
    mark = ['#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.#.##',
            '#..#.#.#..#',
            '#..#.#.#..#']
    return {'o': [outline], 'p': p, 'v': 245, 'g': mark}
