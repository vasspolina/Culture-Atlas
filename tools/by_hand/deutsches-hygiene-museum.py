"""Deutsches Hygiene-Museum, Dresden (Wilhelm Kreis, 1928 to 1930; rebuilt after 1945; renovated by Peter Kulka,
2001 to 2005).

OpenStreetMap maps the building well, in parts square to one another (relation 5651 and its building:parts): the
central block at 25 m, the two low front wings at 10 m with their small courts, the U of three-storey wings round the
big rear court at 17.5 m with two pavilions at 18.6 m at its back corners, and a glass roof over one court of the
south front wing. The plan here is taken from those parts, made symmetric about the axis (the mapped wings differ by a
metre or less side to side). What the mapping lacks is the front of the central block, which the photographs show
(the front from beside the Ballwerfer statue and a 2024 drone view from Lingnerplatz, Wikimedia Commons; a view of the
garden side from the Bluherpark): two pylons rising above the cornice either side of the tall window bay, and the
block's outer bays set back and a little lower. Heights 25, 17.5, 18.6 and 10 m are OpenStreetMap's; the split of
the central block into a 24 m middle, 23 m outer bays and 25.6 m pylons, and the pylons' width (2.6 m) and depth
(15 m), are estimated from the photographs.

`along` runs north-north-east (bearing 32), with the front; along = 0 is the axis through the entrance and the
Ballwerfer. `out` runs east-south-east, towards Lingnerplatz: the low wings reach out = 42, the central block's front
is at out = 12.5, the rear range ends at out = -116.
"""


def draw(h):
    s0 = h.site(32)
    c = s0.at(-14.5, 0)                      # the axis lies 14.5 m south-south-west of the pin
    s = h.site(32, c[1], c[0])
    part = h.part
    p = []

    def poly(pts):
        return s.ring(pts)

    def mirror(pts):
        return [(-a, o) for a, o in reversed(pts)]

    # The low front wings (two storeys on a plinth, 10 m) round the forecourt; the north one has a closed court in its
    # front range, the south one the same court under a glass roof; both have an open court against the central block.
    north = [(13.5, 8), (13.5, 16), (19.5, 16), (19.5, 42), (50.5, 42), (50.5, -19), (35.5, -19), (35.5, -16),
             (24.5, -16), (24.5, -9), (41.5, -9), (41.5, 8)]
    court = [(28.5, 16), (41.5, 16), (41.5, 33), (28.5, 33)]
    p.append([[poly(north), poly(court)], 0, 10.0, 0, '', None, 0])
    p.append(part(poly(mirror(north)), 0, 10.0))
    p.append([[s.box(-41.5, -28.5, 16, 33)], 10.0, 11.6, 1.6, 'skillion', 212, 0])

    # The three-storey U behind (17.5 m): two long wings and the rear range round the big court.
    u = [(24.5, -16), (35.5, -16), (35.5, -116), (-35.5, -116), (-35.5, -16), (-24.5, -16), (-24.5, -97.5),
         (24.5, -97.5)]
    p.append(part(poly(u), 0, 17.5))
    # The pavilions at the back corners of the rear range.
    for a0, a1 in ((21, 31), (-31, -21)):
        p.append(part(s.box(a0, a1, -116, -102), 0, 18.6, 1.0, 'hipped'))

    # The central block: the middle with the hall and the tall window bay, the outer bays set back and lower.
    p.append(part(poly([(-13.5, 12.5), (-13.5, -22), (13.5, -22), (13.5, 12.5)]), 0, 24.0))
    side = [(13.5, 8), (13.5, -22), (7.5, -22), (7.5, -28), (24.5, -28), (24.5, 8)]
    p.append(part(poly(side), 0, 23.0))
    p.append(part(poly(mirror(side)), 0, 23.0))
    # The two pylons either side of the window bay, standing above the cornice.
    for a0, a1 in ((10.9, 13.5), (-13.5, -10.9)):
        p.append(part(s.box(a0, a1, -2, 12.8), 0, 25.6))

    outline = [(-13.5, 12.5), (13.5, 12.5), (13.5, 16), (19.5, 16), (19.5, 42), (50.5, 42), (50.5, -19),
               (35.5, -19), (35.5, -116), (-35.5, -116), (-35.5, -19), (-50.5, -19), (-50.5, 42), (-19.5, 42),
               (-19.5, 16), (-13.5, 16)]
    o = [poly(outline), poly(court), s.box(24.5, 41.5, -9, 8), s.box(-41.5, -24.5, -9, 8),
         poly([(-24.5, -97.5), (24.5, -97.5), (24.5, -28), (-24.5, -28)])]

    # Its mark: the central block with its two pylons and tall windows between the low wings.
    mark = ['...#...#...',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from Lingnerplatz and the Ballwerfer, looking west-north-west at the front.
    return {'o': o, 'p': p, 'v': 302, 'g': mark}
