"""Science Museum, Exhibition Road, South Kensington, London (East Block by Sir Richard Allison, begun 1913, opened in
stages 1919 to 1928; Centre Block 1961 to 1963; Wellcome Wing 2000).

The museum is a long strip running west from Exhibition Road to the back of Imperial College, about 290 m long and
35 to 70 m deep. At the east end the East Block faces Exhibition Road with its Portland stone front: a rusticated
two-storey base, a giant colonnade over the two floors above, a cornice and balustrade, and a slated roof slope set
back behind it. Behind it the strip runs west through the Centre Block, a long hall under a green copper roof with
round stair towers on its north side, to the Wellcome Wing, a tall flat box at the west end.

Sources: OpenStreetMap's outline (way 27765411, "Science Museum", 3 levels, no heights), checked against Esri World
Imagery at zoom 18 (the outline fits the roofs well; the green roof, the stair turrets and the Wellcome Wing's dark
roof read clearly), and the photograph of the Exhibition Road front on Wikimedia Commons ("Science Museum, Exhibition
Road (cropped).jpg"). Published: the architect and dates (Wikipedia). No heights are published that I could find;
all are estimated from the photograph by storeys (base about 9 m, colonnade to the cornice about 22 m, balustrade
24 m, roof slope to 29 m) and from the aerial: the main blocks 24 m, the green hall 24 m with a 5 m round roof,
the Wellcome Wing 27 m, the lower strip on the south side of the hall 18 m. Plan positions come from the mapped
outline; the splits between blocks along the strip were read from the aerial.

`along` runs east (bearing 84), with the strip, so Exhibition Road is at along = 36 and the west end at along = -252;
`out` runs south (bearing 174), so the Imperial College side is at out = -34 to 8 and the south side at out = 36.
The pin stands on the East Block.
"""

OUTLINE = [
    (-251, 35), (-252, -8), (-190, -10), (-190, 5), (-183, 5), (-181, 2), (-180, 1), (-178, 1), (-177, 2), (-175, 3),
    (-174, 5), (-100, 4), (-100, 2), (-99, 1), (-97, 0), (-96, 0), (-94, 1), (-92, 3), (-92, 6), (-79, 6), (-79, 9),
    (-34, 8), (-35, 0), (-27, 0), (-28, -25), (22, -25), (21, -34), (35, -34), (36, -2), (36, 34), (-7, 34), (-7, 36),
    (-36, 36), (-36, 34), (-72, 35), (-72, 32), (-92, 32), (-92, 35), (-94, 36), (-97, 36), (-99, 35), (-99, 41),
    (-104, 41), (-104, 35), (-140, 36), (-169, 36), (-178, 37), (-181, 36), (-182, 34), (-189, 34), (-189, 36),
    (-216, 36), (-216, 34)]


def clip(pts, a0, a1):
    """The part of a ring between two values of along (Sutherland-Hodgman against two lines)."""
    def cut(poly, keep, x):
        out = []
        for i in range(len(poly)):
            p, q = poly[i - 1], poly[i]
            pin, qin = keep(p[0]), keep(q[0])
            if qin:
                if not pin:
                    t = (x - p[0]) / (q[0] - p[0])
                    out.append((x, p[1] + t * (q[1] - p[1])))
                out.append(q)
            elif pin:
                t = (x - p[0]) / (q[0] - p[0])
                out.append((x, p[1] + t * (q[1] - p[1])))
        return out
    r = cut(pts, lambda a: a >= a0, a0)
    return cut(r, lambda a: a <= a1, a1)


def draw(h):
    s = h.site(84, 51.4975, -0.1747)
    part = h.part
    p = []

    def strip(a0, a1, base, top, roof=0, shape=''):
        p.append(part(s.ring(clip(OUTLINE, a0, a1)), base, top, roof, shape))

    # Wellcome Wing, the tall box at the west end.
    strip(-253, -190, 0, 27)
    # The link between the Wellcome Wing and the green hall.
    strip(-190, -170, 0, 22)
    # The Centre Block: the hall under the green copper roof, a lower strip on its south side.
    p.append(part(s.box(-170, -100, 4, 29), 0, 29, 5, 'round'))
    p.append(part(s.box(-170, -100, 29, 36.5), 0, 18))
    p.append(part(s.ring(clip(OUTLINE, -170, -100)), 0, 20))
    # Round stair towers on the north side, with small domes.
    for a, o in ((-178, 4), (-96, 3)):
        p.append(part(s.circle(a, o, 3.5, 16), 0, 28, 3, 'dome'))
    # The rest of the Centre Block, up to the East Block.
    strip(-100, -35, 0, 24)
    # The East Block behind its front, with plant on the roof.
    strip(-35, 24, 0, 24)
    p.append(part(s.box(-20, 5, -15, 20), 24, 28))
    # The front range on Exhibition Road: base and colonnade to the balustrade, then the slated roof slope.
    strip(24, 37, 0, 24)
    p.append(part(s.box(25, 34.5, -24, 33), 24, 29, 5, 'mansard'))
    # The solid end pavilion at the north end of the front and the wing behind it.
    p.append(part(s.box(21, 35.5, -34, -24), 0, 26))

    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 264,
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
