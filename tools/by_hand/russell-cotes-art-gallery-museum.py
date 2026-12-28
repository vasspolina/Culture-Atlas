"""Russell-Cotes Art Gallery & Museum (East Cliff Hall), Bournemouth: 1894 by John Fogarty for Merton and Annie
Russell-Cotes; porch of 1907; east picture gallery 1918-19 by H.E. Hawker; west wing 1990 by the town (list entry).

A villa on the cliff: one storey to the road, three to the garden. The garden front has two round bays with conical
roofs and between them a canted bay under a cut-off pyramid, all with a hood over the top windows; below them a
glazed loggia follows the bays, above a solid basement, with a double flight of steps. A round staircase pavilion with
a dome stands on the road side, a domed conservatory at the west, and flat-roofed galleries at both ends.
Measured: the roof levels and the plan of the house (Environment Agency 1 m lidar), the outline of the galleries
(OpenStreetMap). Levels are from the garden terrace; the road lies 6 m higher, which the model does not show.
Read off photographs of the garden front: storey levels, bays, loggia, steps, conservatory. The road side is known
from above and from the list entry only. The roofs' cast-iron railings and the chimney stacks are left out.

`along` runs east-south-east with the cliff and `out` towards the sea, in metres.
"""
from math import cos, pi, sin


def draw(h):
    s = h.site(113, 50.71762, -1.87064)
    part = h.part
    LEFT, MID, RIGHT = -12.0, -6.0, 0.0      # axes of the three bays
    BASE, LOGGIA, WALL, ROOF = 3.5, 6.6, 11.3, 12.8

    def poly(pts, base, top, roof=0, shape=''):
        return part(s.ring(pts), base, top, roof, shape)

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        return part(s.box(a0, a1, o0, o1), base, top, roof, shape)

    def bow(a, o, r, d0, d1, n=16):
        return [(a + r * cos((d0 + (d1 - d0) * i / n) * pi / 180), o + r * sin((d0 + (d1 - d0) * i / n) * pi / 180))
                for i in range(n + 1)]

    def loggia(d):
        """The line of the loggia, drawn in by d."""
        return ([(6.3 - d, 5.0)] + bow(.4, 10.8, 5.9 - d, 0, 125) + [(-3.6, 15.3 - d), (-8.6, 15.3 - d)]
                + bow(-12.2, 10.8, 5.6 - d, 55, 180) + [(-17.8 + d, 9.0), (-15.5, 9.0)])

    body = [(-15.5, -3.5), (6.3, -3.5), (6.3, 9.5), (5.3, 10.8), (-15.5, 10.8)]

    def inset(d):
        return [(-15.5 + d, -3.5 + d), (6.3 - d, -3.5 + d), (6.3 - d, 9.5 - d), (5.3 - d, 10.8 - d), (-15.5 + d, 10.8 - d)]

    def canted(d, back):
        return [(MID - 3.0 + d, back), (MID + 3.0 - d, back), (MID + 3.0 - d, 12.0), (MID + 1.6 - d * .6, 13.8 - d),
                (MID - 1.6 + d * .6, 13.8 - d), (MID - 3.0 + d, 12.0)]

    p = [
        poly(body, 0, WALL),
        poly(inset(.4), WALL, 12.1), poly(inset(1.0), 12.1, ROOF),
        # The loggia: basement and parapet, the glazed western half, the roof all along.
        poly(loggia(0), 0, BASE),
        poly([(-3.6, 14.9), (-8.6, 14.9)] + bow(-12.2, 10.8, 5.2, 55, 180) + [(-15.5, 9.5), (-3.6, 9.5)], BASE, LOGGIA - .4),
        poly(loggia(-.3), LOGGIA - .4, LOGGIA),
    ]
    p += [part(s.circle(.4 + 5.5 * cos(t * pi / 180), 10.8 + 5.5 * sin(t * pi / 180), .14, 8), BASE, LOGGIA - .4)
          for t in (0, 24, 48, 72, 96, 120)]
    # The bays, the hood that runs round them, and their roofs.
    for a in (LEFT, RIGHT):
        p += [part(s.circle(a, 11.6, 2.6, 32), LOGGIA, WALL), part(s.circle(a, 11.6, 3.5, 32), 9.8, 10.2),
              part(s.circle(a, 11.6, 1.9, 32), WALL, 14.7, 3.4, 'cone')]
    p += [poly(canted(0, 10.0), LOGGIA, WALL), poly(canted(-.8, 10.0), 9.8, 10.2)]
    p += [poly(canted(.5 + .28 * i, 9.4 + .2 * i), WALL + .65 * i, WALL + .65 * (i + 1)) for i in range(4)]
    p += [part(s.ring([(5.3, 10.8), (6.3, 9.5), (6.3, 5.0), (7.1, 5.0), (7.1, 9.8), (5.8, 11.7), (3.0, 11.7), (3.0, 10.8)]),
               9.8, 10.2)]
    # The double steps to the loggia.
    p.append(box(-9.0, -3.0, 15.0, 18.4, 0, 2.7))
    for i in range(4):
        z = 2.7 - .54 * (i + 1)
        p += [box(-3.0 + 1.2 * i, -1.8 + 1.2 * i, 16.5, 18.4, 0, z), box(-10.2 - 1.2 * i, -9.0 - 1.2 * i, 16.5, 18.4, 0, z)]
    # Road side: the round staircase pavilion with its dome.
    p += [part(s.circle(-.2, -4.2, 3.0, 32), 0, 10.0), part(s.circle(-.2, -4.2, 3.0, 32), 10.0, 13.6, 3.6, 'dome')]
    # The conservatory between house and west wing, and the link behind it.
    p += [part(s.circle(-20.0, 10.6, 2.7, 28), 0, 4.8), part(s.circle(-20.0, 10.6, 2.7, 28), 4.8, 6.6, 1.8, 'dome'),
          box(-23.5, -15.5, 5.5, 9.6, 0, 5.4)]
    # The west wing with its round bay, and the east gallery with its parapet and two roof lights.
    p += [poly([(-36.5, 9.4), (-33.0, -3.5), (-15.5, -3.5), (-15.5, 1.0), (-23.5, 1.0), (-23.5, 10.6)], 0, 7.9),
          part(s.circle(-29.5, 10.6, 3.4, 28), 0, 6.8), part(s.circle(-29.5, 10.6, 3.4, 28), 6.8, 9.0, 2.2, 'cone')]
    east = [(10.4, -4.0), (32.2, -6.5), (32.6, -7.9), (44.1, -8.7), (45.6, -7.2), (25.6, 8.9), (10.4, 9.0)]
    inner = [(10.9, -3.5), (32.6, -6.0), (33.0, -7.4), (43.9, -8.2), (44.8, -7.2), (25.4, 8.4), (10.9, 8.5)]
    rim = poly(east, 8.4, 9.1)
    rim[0].append(s.ring(inner))
    p += [poly(east, 0, 8.4), rim, box(6.3, 10.4, -3.5, 8.0, 0, 7.3),
          box(13.2, 14.8, -1.5, 6.5, 8.4, 9.6), box(20.2, 21.8, -1.5, 6.5, 8.4, 9.6)]
    mark = ['..#.....#..',
            '..#.###.#..',
            '.###.#.###.',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '####...####']
    outline = [(-36.5, 9.4), (-33.0, -3.5), (-3.1, -3.5), (-2.0, -6.6), (1.6, -6.6), (2.7, -3.5), (10.4, -4.0)] + east[1:] + [
        (6.3, 9.0)] + bow(.4, 10.8, 5.9, 0, 125) + [(-3.6, 15.3), (-8.6, 15.3)] + bow(-12.2, 10.8, 5.6, 55, 180) + [
        (-17.8, 9.6), (-23.5, 10.6)]
    # From the garden, a little from the west.
    return {'o': [s.ring(outline)], 'p': p, 'v': 35, 'g': mark}
