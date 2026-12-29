"""Museum Siam, Sanam Chai Road, Bangkok: the former Ministry of Commerce (Mario Tamagno and E. G. Gollo, about 1922).

Three storeys and an attic of oval windows on a long plan, with a bay in the middle and one at each end that stand
forward to the lawn. The plan is OpenStreetMap's outline (way 104352255), which agrees with Esri World Imagery once the
lean of the building in that picture is allowed for; the roofs are read off the same picture. Front and garden side from
three photographs on Flickr. Estimated: every height, scaled from people at the door and from the 13.4 m middle bay:
cornice 16 m, parapet 17.8, ridge 20.6.

`along` runs with the front (bearing 118.7), `out` runs away from the entrance lawn; both from the record's pin.
"""


def draw(h):
    s = h.site(118.7, 13.7439935, 100.4938519)
    b, part = s.box, h.part
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape='', fall=None):
        q = part(b(a0, a1, o0, o1), z0, z1, roof, shape)
        q[5] = fall
        p.append(q)

    ends = ((-9.7, -0.5), (42.8, 52.0))
    # The walls, the plinth course between ground floor and first floor, and the cornice that runs round everything.
    for e, z0, z1 in ((0, 0, 5.2), (.3, 5.2, 5.7), (0, 5.7, 15.2), (.8, 15.2, 16)):
        add(-9.7 - e, 52 + e, -36.8 - e, -20.4 + e, z0, z1)
        for a0, a1 in ends:
            add(a0 - e, a1 + e, -40.8 - e, -36.8 - e, z0, z1)
        add(13.4 - e, 27 + e, -43.8 - e, -36.8 - e, z0, z1)
    add(13.6, 27.2, -20.4, -17.6, 0, 16.2)
    add(12.9, 27.9, -20.4, -16.9, 16.2, 17)
    # Hipped roofs: the long one, and one across it over each bay.
    add(-9.7, 52, -36.8, -20.4, 16, 20.6, 4.6, 'hipped')
    add(13.6, 27, -43, -17.4, 16.6, 21, 4.4, 'hipped', 118.7)
    for a0, a1 in ends:
        add(a0, a1, -40.8, -26, 16, 18.8, 2.8, 'hipped', 118.7)
    # The parapet with the ministry's name over the entrance, and the canopy below it.
    add(13.2, 27, -44.4, -43.4, 16, 17.2)
    add(16.4, 24, -44.5, -43.3, 17.2, 18)
    for a in (13.2, 25.8):
        add(a, a + 1.2, -44.5, -43.3, 17.2, 18.2)
    add(13.8, 26.4, -47, -43.8, 5.5, 5.9)
    # The garden side: a sun canopy over each row of windows.
    for z in (5.1, 9.9, 14.2):
        add(-9, 13, -20.4, -19, z, z + .3)
        add(28, 51.4, -20.4, -19, z, z + .3)
        add(14, 26.8, -17.6, -16.3, z, z + .3)
    add(18.4, 22.4, -17.6, -16.2, 6.4, 7.4)
    outline = [s.ring([(-9.7, -20.4), (-9.7, -40.8), (-.5, -40.8), (-.5, -36.8), (13.4, -36.8), (13.4, -43.8), (27, -43.8),
                       (27, -36.8), (42.8, -36.8), (42.8, -40.8), (52, -40.8), (52, -20.4), (27.2, -20.4), (27.2, -17.6),
                       (13.6, -17.6), (13.6, -20.4)])]
    # The front: the middle bay under its name, a bay at each end, rows of windows between.
    mark = ['....###....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': outline, 'p': p, 'v': 200, 'g': mark}
