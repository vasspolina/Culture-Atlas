"""Museum Insel Hombroich, Minkel 2, Neuss: the pavilions Erwin Heerich designed as "walk-in sculptures", spread through
a park on the Erft, with the cafeteria and the Rosa Haus.

The museum is not one building. Its own page of buildings (inselhombroich.de/de/bauten/insel-hombroich) names and dates
each with its size: Hohe Galerie, Orangerie and Graubner-Pavillon (1984), Labyrinth (1988), Turm (1989), Kassenhaus
(1992), Schnecke, Zwölf-Räume-Haus and Tadeusz-Pavillon (1993), Atelierhaus (1996), and the Rosa Haus (1816). All of
these are drawn, each where it stands. The Kutscherhaus, the barn, the Anatol studio, the Soumagne-Klause, the nursery
and the farm at Minkel are left out: no gallery is in them.

Measured: outlines and roof levels from North Rhine-Westphalia's open building model and 0.5 m surface heights, checked
on the state aerial; each height is above the ground at that pavilion (the park falls about 10 m to the river meadow, and
the drawing stands everything on one level). They agree with the museum's sizes (Turm 10 x 10 x 10 m, Tadeusz 10 x 10 x
25 m), except the Labyrinth, given as 10 m high, which rises about 6 m above the ground. The Labyrinth's roof is 7 x 7
folded squares, each with its ridge on a diagonal, read off the aerial; the Zwölf-Räume-Haus has 14 low gabled roofs.
Estimated: the inner fold heights to about 0.2 m. The glass tents sunk behind the Tadeusz parapet and the saw-tooth
glass behind the Atelierhaus parapet are drawn as flat tops.
Photographs: the museum's own, one of each pavilion.

`along` runs north, `out` east, from 51.14553, 6.657146 in the middle of the park; the pin is at the Kassenhaus.
"""
import math


def draw(h):
    s = h.site(0, 51.14553, 6.657146)
    p, o = [], []

    def flat(pts, top, base=0):
        p.append(h.part(s.ring(pts), base, top))

    def lean(site, pts, base, low, high, down, turn=0):
        """A roof in one plane, falling along `down` (along, out)."""
        q = h.part(site.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = round((math.degrees(math.atan2(down[1], down[0])) + turn) % 360, 1)
        p.append(q)

    def ground(pts):
        o.append(s.ring(pts))

    # Turm: a square of 10 m in four quarters, two of them high.
    turm = [(62.9, 172.2), (72.9, 172.2), (72.9, 182.3), (62.9, 182.3)]
    ground(turm)
    flat(turm, 6.2)
    flat([(62.9, 172.2), (68.8, 172.2), (68.8, 176.6), (72.9, 176.6), (72.9, 182.3), (67.3, 182.3), (67.3, 178.1), (62.9, 178.1)], 10.2)

    # Hohe Galerie: the high hall, and a lower one of the same length under a leaning glass roof.
    high = [(-273.9, 89.0), (-276.0, 73.1), (-271.0, 72.4), (-268.9, 88.4)]
    low = [(-266.8, 104.1), (-271.8, 104.8), (-273.9, 89.0), (-268.9, 88.4)]
    ground([(-276.0, 73.1), (-271.0, 72.4), (-266.8, 104.1), (-271.8, 104.8)])
    flat(high, 10.2)
    lean(s, low, 0, 5.3, 7.4, (-1, .13))

    # Orangerie: one leaning roof.
    k = -281.6
    orang = [(k - 92.7, 131.7), (k - 86.7, 117.9), (k - 82.1, 119.9), (k - 88.1, 133.6)]
    ground(orang)
    lean(s, orang, 0, 3.0, 5.0, (-13.8, -6.0))

    # Graubner-Pavillon: two round rooms grown together, the smaller one of brick, the larger half glazed.
    def bow(c, r, a0, a1, n):
        return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
                for i in range(n + 1)]
    big, small = (k - 34.3, 188.8), (k - 40.2, 189.4)
    graub = bow(big, 6.0, -156, 145, 24) + bow(small, 3.0, 75, 270, 12)
    ground(graub)
    flat(graub, 5.3)

    # Rosa Haus, the villa of 1816: three storeys under a hipped roof.
    rosa = [(k - 116.4, 46.6), (k - 106.3, 50.7), (k - 109.9, 59.6), (k - 120.1, 55.4)]
    ground(rosa)
    p.append(h.part(s.ring(rosa), 0, 14.1, 3.6, 'hipped'))

    # Cafeteria: low and flat, with a covered terrace cut into it.
    cafe = [(-70.9, 16.4), (-89.2, 8.5), (-97.2, 26.9), (-89.2, 30.2), (-87.8, 26.7), (-85.3, 27.8), (-86.7, 31.5), (-78.9, 34.9),
            (-77.1, 30.9), (-81.0, 29.3), (-76.2, 18.4), (-72.5, 20.0)]
    ground(cafe)
    flat(cafe, 4.0)

    # Schnecke: three wings coiled round a three-cornered court, all in one square.
    snail = [(9.7, -37.9), (14.4, -42.6), (14.6, -34.2), (18.7, -38.4), (28.0, -29.4), (14.7, -15.8), (10.0, -20.4)]
    ground(snail)
    q = h.part(s.ring(snail), 0, 5.9)
    q[0].append(s.ring([(20.6, -29.3), (16.5, -24.8), (16.6, -33.2)]))
    p.append(q)

    # Tadeusz-Pavillon: a brick box.
    tad = [(-208.1, -139.8), (-183.9, -133.3), (-186.5, -123.6), (-210.6, -130.1)]
    ground(tad)
    flat(tad, 10.1)

    # Kassenhaus: two wings under leaning roofs that meet in a valley.
    ground([(199.2, 69.3), (191.4, 67.7), (188.2, 82.8), (211.7, 87.8), (213.3, 80.0), (197.7, 76.7)])
    lean(s, [(197.7, 76.7), (213.3, 80.0), (211.7, 87.8), (188.2, 82.8)], 0, 3.6, 6.3, (.21, -1))
    lean(s, [(199.2, 69.3), (191.4, 67.7), (188.2, 82.8), (197.7, 76.7)], 0, 3.6, 6.3, (1, .21))

    # Atelierhaus: low rooms round a higher, turned square hall.
    atel = [(181.8, 134.1), (180.4, 132.9), (198.9, 111.9), (200.8, 109.6), (206.1, 114.2), (204.1, 116.5), (207.2, 119.2), (210.1, 117.5),
            (220.2, 134.8), (211.7, 139.8), (213.9, 141.7), (203.7, 153.4), (197.6, 148.0)]
    ground(atel)
    flat(atel, 4.6)
    flat([(194.0, 129.0), (210.1, 118.6), (220.2, 134.8), (203.8, 144.7)], 6.4)

    # Labyrinth, in its own frame turned 24 degrees.
    c = s.at(-147.5, 164.5)
    t = h.site(24, c[1], c[0])
    a0, o0, da, do = -20.1, -20.1, 38.5 / 7, 39.0 / 7
    o.append(t.box(a0, a0 + 7 * da, o0, o0 + 7 * do))
    p.append(h.part(t.box(a0, a0 + 7 * da, o0, o0 + 7 * do), 0, 5.5))
    for r in range(7):
        for n in range(7):
            x0, x1, y0, y1 = a0 + n * da, a0 + (n + 1) * da, o0 + r * do, o0 + (r + 1) * do
            if min(r, n, 6 - r, 6 - n) == 1:      # the second ring's ridges run the other way
                lean(t, [(x0, y0), (x1, y0), (x1, y1)], 5.5, 5.5, 6.2, (da, -do), 24)
                lean(t, [(x0, y0), (x1, y1), (x0, y1)], 5.5, 5.5, 6.2, (-da, do), 24)
            else:
                lean(t, [(x0, y0), (x1, y0), (x0, y1)], 5.5, 5.5, 6.2, (-da, -do), 24)
                lean(t, [(x1, y0), (x1, y1), (x0, y1)], 5.5, 5.5, 6.2, (da, do), 24)

    # Zwölf-Räume-Haus: two long gabled roofs across the middle, shorter ones either side.
    c = s.at(-49.5, -168.5)
    t = h.site(24, c[1], c[0])
    o.append(t.box(-19.5, 19.9, -13.2, 13.3))

    def gable(a0, a1, o0, o1):
        p.append(h.part(t.box(a0, a1, o0, o1), 0, 6.9, 1.1, 'gabled'))
    gable(-6.2, 0, -13.2, 13.3)
    gable(0, 6.4, -13.2, 13.3)
    for i in (0, 1):
        for y0, y1 in ((-13.2, -6.4), (6.4, 13.3)):
            gable(*((-19.5, -12.6) if i == 0 else (12.9, 19.9)), y0, y1)
            gable(*((-12.6, -6.2) if i == 0 else (6.4, 12.9)), y0, y1)
        for y0, y1 in ((-6.4, 0), (0, 6.4)):
            gable(*((-19.5, -6.2) if i == 0 else (6.4, 19.9)), y0, y1)

    # The mark: the Turm, half high, half low, with its door.
    mark = ['######.....',
            '#....#.....',
            '#....####..',
            '#....#..#..',
            '#....######',
            '#.........#',
            '#.........#',
            '#...##....#',
            '#...##....#',
            '#...##....#',
            '###########']
    return {'o': o, 'p': p, 'v': 0, 'g': mark}
