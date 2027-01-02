"""Nassau County Museum of Art, 1 Museum Drive, Roslyn Harbor, New York.

The neo-Georgian country house that Ogden Codman Jr. designed for Lloyd Bryce about 1900, later the Childs Frick estate
"Clayton" (the museum's history page): a brick block with two wings to the front, a columned porch between them, and on
the garden side two small pavilions joined to the house by curved passages. A flat-roofed wing stands behind the south
passage. The open-sided party tent in front of that wing is cloth and is not drawn.

Measured in the open USGS laser survey of 2014, all above the terrace on which the house stands (56.1 m above sea; the
drive lies 1.4 m lower and is not drawn): eaves 9.8 m, flat top of the roof 13.6, porch 5.0, pavilions 6.0 at the eaves
and 8.3 at the top, passages and south wing 4.9. Plan from the same survey; OpenStreetMap's outline agrees within 2 m.
Estimated from photographs: the columns, the size of the roof dormers, the depth of the middle bay on the garden side.

`along` runs south-south-east (bearing 155) with the entrance front, `out` runs from the garden towards the drive.
"""


def draw(h):
    s = h.site(155, 40.8097, -73.6429)
    P = []

    def box(a0, a1, o0, o1, lo, hi, roof=0, shape=''):
        P.append(h.part(s.box(a0, a1, o0, o1), lo, hi, roof, shape))

    E, H = 9.8, 13.6
    L, R, B, F, C = -8.3, 21.4, -16.8, 2.4, -.3            # left, right, back, front of the wings, front of the centre
    l, r = 1.1, 12.0                                       # inner sides of the wings
    ml, mr, b, c, f = -3.6, 16.7, -12.0, -5.0, -2.3        # edges of the flat top, ends of the wing ridges
    # the house
    house = [(L, B), (R, B), (R, F), (r, F), (r, C), (l, C), (l, F), (L, F)]
    P.append(h.part(s.ring(s.inset(house, .5)), 0, 9.3))
    P.append(h.part(s.ring(house), 9.3, E))
    box(ml, mr, b, c, E, H)
    for edge, line in (
            (((L, B), (R, B)), ((ml, b), (mr, b))),
            (((L, B), (L, F)), ((ml, b), (ml, f))), (((R, B), (R, F)), ((mr, b), (mr, f))),
            (((l, C), (r, C)), ((ml, c), (mr, c))),
            (((l, F), (l, C)), ((ml, f), (ml, c))), (((r, F), (r, C)), ((mr, f), (mr, c))),
            (((L, F), (l, F)), ((ml - .03, f), (ml + .03, f))), (((R, F), (r, F)), ((mr + .03, f), (mr - .03, f)))):
        P.append(s.slope(edge, line, E, H))
    # dormers: five to the drive, seven to the garden
    for a, w, o in ((ml, .65, F), (mr, .65, F), (2.6, .65, C), (6.55, 1.5, C), (10.5, .65, C)):
        box(a - w, a + w, o - 3.4, o - .8, E, 12.3)
    for a in (-3.9, 2.3, 4.5, 6.6, 8.7, 10.9, 17.0):
        box(a - .7, a + .7, B + .8, B + 3.4, E, 12.3)
    # the porch, and the middle bay towards the garden
    for a in (1.45, 3.5, 5.55, 7.6, 9.65, 11.65):
        P.append(h.part(s.circle(a, 1.7, .25, 10), 0, 4.2))
    box(l - .5, r + .5, C - .5, 2.1, 4.2, 5.0)
    box(1.8, 11.3, -18.1, B + .5, 0, 5.2)
    # the pavilions, the passages, the south wing
    for a0, a1, o0, o1 in ((-21.4, -10.4, -25.9, -17.6), (23.9, 34.6, -26.4, -18.0)):
        box(a0 + .4, a1 - .4, o0 + .4, o1 - .4, 0, 5.7)
        box(a0, a1, o0, o1, 5.7, 8.3, 2.3, 'hipped')
    P.append(h.part(s.arc(-7.8, -19.6, 4.6, 6.6, 90, 180, 10), 0, 4.9))
    P.append(h.part(s.arc(20.9, -19.6, 4.6, 6.6, 0, 90, 10), 0, 4.9))
    box(20.9, 38.0, -14.6, -10.0, 0, 4.9)
    box(25.6, 38.0, -18.2, -14.6, 0, 4.9)
    P.append(h.part(s.ring([(26.6, -10), (33.0, -10), (31.6, -8.4), (28.0, -8.4)]), 0, 4.9))

    o = [s.ring([(L, B), (R, B), (R, F), (L, F)]), s.box(-21.4, -10.4, -25.9, -17.6), s.box(23.9, 34.6, -26.4, -18.0),
         s.box(21.4, 38.0, -18.0, -10.0)]
    return {'o': o, 'p': P, 'v': 65,
            'g': ['..#.....#..', '.#########.', '###########', '###########', '#.#.###.#.#', '###########', '###########',
                  '#.#.#.#.#.#', '#.#.#.#.#.#']}
