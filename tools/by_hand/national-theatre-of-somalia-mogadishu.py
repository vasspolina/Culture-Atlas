"""National Theatre of Somalia, Mogadishu (designed by Chinese engineers, opened in 1967; ruined in the civil war,
repaired in 2012 and again before it reopened in 2020).

A raised hall whose floor climbs towards the street, so its underside slopes: low at the stage and high over the open
ground floor at the front, where a wide screen of bars hangs over the forecourt. Behind stands the stage tower.

Measured: the plan of the hall and the tower, from OpenStreetMap (relation 18919635), which lies on the satellite
picture; the front strip, the side strip and the block round the tower's foot, from that picture. Estimated: every
height. The screen is 8.3 m tall against its own width in a photograph; its top at 14 m and the tower's at 23 m come from
comparing three photographs. Seen: the front, from a postcard and from a drone or high window; the
north-east side with the tower, in an older photograph; and from above. The south-west side and the back are not seen.
The renewed colours and any change to the front since 2020 are not checked. The small sheds to the west are left out.

`along` runs east-north-east with the front (bearing 62.4), `out` runs to the street in front of it.
"""

B = 62.4


def draw(h):
    s = h.site(B, 2.0374313, 45.3374894)
    part, box = h.part, s.box
    p = [
        # The low forecourt wall and terrace, and the closed ground floor set back under the hall.
        part(box(-16, 18.3, 9, 21.5), 0, .9),
        part(box(-12, 14, -14.5, 9), 0, 5.4),
        # The thin terrace roof that runs along the front, lower than the hall.
        part(box(-14.5, 16.8, 9, 20.5), 4, 4.4),
    ]
    # The hall, in slices across: its underside climbs from the stage to the street.
    for o0, o1, z in ((-14.5, -9, 3), (-9, -3.5, 3.6), (-3.5, 2, 4.2), (2, 7.5, 4.8), (7.5, 14.5, 5.4)):
        p.append(part(box(-15.4, 17.4, o0, o1), z, z + 1.4))
    p.append(part(box(-14.6, 16.4, -14.5, 14.5), 5, 13.2))
    # The posts between the panels of the side walls.
    for o in (-9.5, -4.7, .1, 4.9, 9.7):
        p.append(part(box(16.4, 17, o - .3, o + .3), 5, 13.2))
        p.append(part(box(-15.2, -14.6, o - .3, o + .3), 5, 13.2))
    # The roof, which hangs over the side walls, with its low ridge.
    p.append(part(box(-15.8, 18.4, -14.5, 14.8), 13.2, 13.8))
    g = part(box(-15.6, 15.7, -14.5, 14.5), 13.8, 15.2, 1.3, 'gabled')
    g[5] = B
    p.append(g)
    # The screen over the street: a broad frame, and the field of bars standing a little in front of it.
    p.append(part(box(-16.2, 18.6, 14.5, 18), 5.6, 14))
    p.append(part(box(-13.3, 15.7, 18, 18.4), 7.6, 14.3))
    for z in (8.9, 10.2, 11.5, 12.8):
        p.append(part(box(-13.3, 15.7, 18.4, 18.6), z, z + .25))
    # The columns under it.
    for a in (-13, -7.3, -1.6, 4, 9.7, 15.4):
        p.append(part(s.circle(a, 16.2, .4, 10), .9, 5.6))
    # The block at the back, and the stage tower that rises out of it.
    p.append(part(box(-13.8, 19.6, -30.6, -14.5), 0, 13.6))
    p.append(part(box(-13.2, 9.8, -30.2, -15), 13.6, 22.4))
    # The tower's end walls stand a little above its roof.
    for a in (-13.2, 9.3):
        p.append(part(box(a, a + .5, -30.2, -14.8), 22.4, 23))
    outline = s.ring([(-16.2, 18.4), (18.6, 18.4), (18.6, -14.5), (19.6, -14.5), (19.6, -30.6), (-13.8, -30.6),
                      (-13.8, -14.5), (-16.2, -14.5)])
    mark = ['...#####...',
            '...#####...',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#..#..#.#.',
            '.#..#..#.#.']
    return {'o': [outline], 'p': p, 'v': 305, 'g': mark}
