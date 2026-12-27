"""Museo Ferroviario Nacional de Tacna: the terminus of the Tacna-Arica railway, second half of the 19th century, a museum since
1978, restored 2017-2023 and reopened in September 2023 (Andina, Plan Copesco).

Measured: the plan of every building, from OpenStreetMap, which lies exactly on Esri World Imagery. From photographs (Flickr,
Andina, from both sides of the yard): the two-storey station house with its veranda and gallery on posts under a low hipped
roof; the clock tower, an open timber arch over the track with a railed deck, an eight-sided clock stage and a dome; the
footbridge between the two; the long gabled shed behind the house; the engine hall open at the sides and its closed store.
Estimated: all heights, from doors, people and fence. The two far sheds are seen only at a distance and from above; the piece
of the long shed without its cladding in the image is drawn as an open roof.
`along` runs down the tracks towards the gate on Avenida 2 de Mayo (bearing 133), `out` runs to its right, south-west.
"""


def draw(h):
    s = h.site(133, -18.0127, -70.2550)
    part, box = h.part, s.box
    p, outlines = [], []

    def gable(a0, a1, o0, o1, base, eave, ridge, tilt=0):
        """A shed with its ridge along the tracks; base > 0 leaves it open below."""
        d = tilt * (a1 - a0)
        ring = s.ring([(a0, o0), (a1, o0 + d), (a1, o1 + d), (a0, o1)])
        p.append(part(ring, base, ridge, ridge - eave, 'gabled'))
        return ring

    def posts(a0, a1, o, n, top, tilt=0):
        for i in range(n):
            a = a0 + (a1 - a0 - .4) * i / (n - 1)
            c = o + tilt * (a - a0)
            p.append(part(box(a, a + .4, c - .2, c + .2), 0, top))

    # The station house: walls, veranda posts, gallery, hipped roof.
    outlines.append(box(48.6, 66.2, -19, -5.4))
    p.append(part(box(50.6, 64.2, -19, -7.4), 0, 7.8))
    p.append(part(box(48.6, 66.2, -19, -5.4), 4, 4.35))
    for o0, o1, a0, a1 in ((-5.55, -5.4, 48.6, 66.2), (-19, -5.4, 48.6, 48.75), (-19, -5.4, 66.05, 66.2)):
        p.append(part(box(a0, a1, o0, o1), 4.35, 5.3))
    for i in range(6):
        a = 48.6 + i * 3.47
        p.append(part(box(a, a + .25, -5.65, -5.4), 0, 7.8))
    for a in (48.6, 65.95):
        for o in (-18.8, -14.4, -10):
            p.append(part(box(a, a + .25, o, o + .25), 0, 7.8))
    p.append(part(box(48, 66.8, -19.4, -4.8), 7.8, 8.1))
    p.append(part(box(48.3, 66.5, -19.2, -5.1), 8.1, 9.5, 1.4, 'hipped'))
    # The low gatehouse beside it.
    p.append(part(box(66.4, 70, -20, -11), 0, 3.4))

    # The clock tower over the track, and the footbridge from the gallery.
    a, o = 70, 0
    oct_ = lambda r, c: s.ring([(a - r, o - c), (a - c, o - r), (a + c, o - r), (a + r, o - c), (a + r, o + c), (a + c, o + r), (a - c, o + r), (a - r, o + c)])
    outlines.append(oct_(3.2, 1.9))
    for da, do in ((-2.9, -1.7), (-1.7, -2.9), (1.7, -2.9), (2.9, -1.7), (2.9, 1.7), (1.7, 2.9), (-1.7, 2.9), (-2.9, 1.7)):
        p.append(part(box(a + da - .25, a + da + .25, o + do - .25, o + do + .25), 0, 5))
    p.append(part(oct_(3.2, 1.9), 4.5, 5.1))
    p.append(part(oct_(3.6, 2.1), 5.1, 5.4))
    for a0, a1, o0, o1 in ((-3.5, -3.4, -2, 2), (3.4, 3.5, -2, 2), (-2, 2, -3.5, -3.4), (-2, 2, 3.4, 3.5)):
        p.append(part(box(a + a0, a + a1, o + o0, o + o1), 5.4, 6.3))
    p.append(part(s.circle(a, o, 1.35, 8), 5.4, 8.3))
    p.append(part(s.circle(a, o, 1.6, 8), 8.3, 8.5))
    p.append(part(s.circle(a, o, 1.35, 16), 8.5, 9.7, 1.2, 'dome'))
    p.append(part(s.circle(a, o, .1, 6), 9.7, 10.9))
    p.append(part(box(64.8, 66.2, -5.4, -2.6), 4, 4.35))
    p.append(part(box(66.2, 67, -3.6, -2), 4.35, 4.9))

    # The long shed behind the house: closed, then the open roof, then closed.
    outlines.append(gable(0, 45.3, -17.3, -5.4, 0, 4.4, 6.8, -.035))
    outlines.append(gable(-20.5, -.4, -17, -2.8, 3.9, 4.3, 6.8, -.01))
    posts(-20.5, -.4, -3.2, 6, 3.9)
    posts(-20.5, -.4, -16.6, 6, 3.9)
    outlines.append(gable(-40, -20.5, -16.6, -3.2, 3.9, 4.3, 6.8, -.01))
    posts(-40, -20.5, -3.6, 5, 3.9)
    posts(-40, -20.5, -16.2, 5, 3.9)
    outlines.append(gable(-86.8, -40, -15.2, -2, 0, 4.4, 6.8, -.027))
    # The engine hall, open at the sides, and the closed store along Calle Blondell.
    outlines.append(gable(-30, 17.6, 9.4, 21.8, 4.6, 5, 7.6, -.012))
    posts(-30, 17.6, 9.8, 9, 4.6, -.012)
    outlines.append(gable(-32.5, 49.3, 22.7, 28.7, 0, 4, 5.4, -.021))
    outlines.append(gable(51.6, 63.4, 20.6, 27.6, 0, 4, 5.4))
    # The sheds further up the line.
    outlines.append(gable(-55.5, -37.4, 22.6, 34.4, 0, 4.4, 6.6))
    outlines.append(gable(-145.7, -55.5, 24.6, 36.6, 0, 4.4, 6.8, -.02))
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '###########',
            '.#########.',
            '.##.....##.',
            '.##.....##.',
            '.##.....##.',
            '.##.....##.',
            '.##.....##.']
    return {'o': outlines, 'p': p, 'v': 350, 'g': mark}
