"""Chernihiv Regional Art Museum (Hryhorii Galagan), in the former girls' gymnasium of 1899, Chernihiv.

Two storeys of brick on a tall basement, round a yard open to the north-east: a taller centre block with an attic wall
stands forward between two wings, and the west wing runs back to a wider rear block under a higher roof.

Damage: a shell in the yard in the siege of 2022 broke every window and wrecked the restorers' rooms (suspilne.media; the note
on the building in OpenStreetMap says facades, windows and some interiors). The walls and roofs stand and are drawn.
Sources: OpenStreetMap (way 53580297), which has the shape of Esri's aerial of 2018 but lies 2 to 4 m from its roofs,
as they lean there; a raised picture after the damage (renovationmap.org) and three from the ground (emuseum.ua,
ui.org.ua, medium.com).
Heights, no survey: solved from those four together on the outline's corners, above the ground at the front, to about
0.3 m: wings' eaves 12.7, centre eaves 14.5, attic wall 16.6; ridges 16.9 (wing) and 18.8 (centre) to 0.5 m. By one
photograph: rear block's ridge 18.5. The centre stands forward 2.6 m by the photographs, 4 on the map: 3.3 drawn.
Estimated: the lower strip behind the centre. A low annex in the yard is left out: no picture shows its height.

`along` runs south-east (bearing 140) along the front, `out` runs south-west, to the front.
"""


def draw(h):
    s = h.site(140, 51.490208, 31.309796)
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': h.part(s.box(a0, a1, o0, o1), b, t, r, k)
    strip = B(-1.1, 21.9, -2.9, 1.3, 0, 12.7, 1.2, 'skillion')
    strip[5] = 50
    p = [
        # west wing, its front room deeper towards the centre
        B(-18, -3.9, -21.3, 14.3, 0, 12.7),
        B(-3.9, -1.2, 1.5, 14.3, 0, 12.7),
        B(-18.5, -3.4, -21.3, 14.8, 12.7, 16.9, 4.2, 'hipped'),
        B(-18.5, -0.8, 0.5, 14.8, 12.7, 16.9, 4.2, 'hipped'),
        # rear block
        B(-21.4, -0.6, -48, -21.4, 0, 12.7),
        B(-21.9, -0.1, -48.5, -20.9, 12.7, 18.5, 5.8, 'hipped'),
        # east wing
        B(23.7, 39.5, -23.5, 14.3, 0, 12.7),
        B(22, 23.7, 1.3, 14.3, 0, 12.7),
        B(23.2, 40, -24, 14.8, 12.7, 16.9, 4.2, 'hipped'),
        B(21.6, 40, 0.5, 14.8, 12.7, 16.9, 4.2, 'hipped'),
        # centre
        B(-1.3, 22, 1.3, 17.6, 0, 14.5),
        B(-1.8, 22.5, 0.8, 18.1, 14.5, 18.8, 4.3, 'hipped'),
        B(3.6, 17.2, 16.6, 17.6, 14.5, 16.6),
        strip,
    ]
    o = [(-21.4, -48), (-21.4, -21.3), (-18, -21.3), (-18, 14.3), (-1.3, 14.3), (-1.3, 17.6), (22, 17.6), (22, 14.3),
         (39.5, 14.3), (39.5, -23.5), (23.7, -23.5), (23.7, 1.3), (21.9, 1.3), (21.9, -2.9), (-1.1, -2.9), (-1.1, 1.5),
         (-3.9, 1.5), (-3.9, -21.4), (-0.6, -21.4), (-0.6, -48)]
    return {'o': [s.ring(o)], 'p': p, 'v': 65, 'g': [
        '....###....',
        '...#####...',
        '...#####...',
        '####.#.####',
        '#.##.#.##.#',
        '###########',
        '#.##.#.##.#',
        '####.#.####',
        '###########']}
