"""National Library of Wales, Aberystwyth (Sidney Greenslade, begun 1911; centre block by Charles Holden to
a changed version of that design; book stacks added behind, 1931 and 1982).

Measured: plan and heights are read from the Welsh Government's 1 m lidar surface model and agree with OpenStreetMap's
outline to about 2 m. Heights count from the terrace at the foot of the front (57 m above datum). Shapes are from
photographs on Geograph (the front from the steps below, from the south-west, the centre close up) and the Esri satellite
view. Estimated: the columns and steps of the entrance, the raised pieces of the parapet, and the roofs over the middle
of the front building, which are simplified. The separate houses to the north are left out. Architects and dates:
Wikipedia. `along` runs back from the
front to the east; `out` runs along the front to the south.
"""


def draw(h):
    s = h.site(85.5, 52.414384, -4.068469)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def ring(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))
    # The front: two long wings that end in pavilions towards the sea, each with an attic block set back behind its parapet.
    for o0, o1 in ((-38.6, -20.8), (25.8, 43.4)):
        box(-26.2, 28.6, o0, o1, 0, 15.0)
        box(-25.0, 27.4, o0 + 1.8, o1 - 1.8, 15.0, 17.6, 1.2, 'hipped')
        box(-26.8, -25.4, o0 + 5.0, o1 - 5.0, 0, 16.6)
    # The set-back lengths between them and the centre block, with its raised parapet and the recessed entrance.
    box(-24.0, -14.4, -20.8, 25.8, 0, 15.4)
    box(-22.0, -14.8, -20.8, 25.8, 15.4, 17.2, 1.0, 'gabled')
    box(-26.4, -14.4, -11.8, 18.2, 0, 15.6)
    box(-27.6, -26.4, -11.8, 0.4, 0, 15.6)
    box(-27.6, -26.4, 6.0, 18.2, 0, 15.6)
    box(-27.6, -26.4, 0.4, 6.0, 13.6, 15.6)
    for o in (1.4, 5.0):
        p.append(part(s.circle(-27.0, o, 0.5, 10), 3.6, 13.6))
    box(-27.0, -24.6, -10.6, 17.0, 15.6, 17.0)
    box(-27.6, -25.6, -0.6, 7.0, 17.0, 17.8)
    box(-19.0, -13.4, -12.0, -4.0, 15.6, 18.4)
    box(-19.0, -13.4, 9.6, 17.6, 15.6, 18.4)
    # The terrace and steps up to the entrance.
    box(-29.6, -26.4, 0.0, 6.4, 0, 3.6)
    box(-32.0, -29.6, -4.0, 10.4, 0, 2.0)
    # Behind the centre, between the wings: halls and book stacks at several heights round two courts.
    box(-14.4, 1.6, -2.4, 7.4, 0, 14.9, 1.6, 'gabled')
    box(-14.4, 1.6, -5.0, 9.8, 0, 12.6)
    box(-14.0, -4.0, -20.8, -9.6, 0, 7.1)
    box(-4.0, 7.0, -20.8, -10.0, 0, 10.4)
    box(-1.6, 5.0, -10.0, 25.8, 0, 13.0)
    box(7.0, 16.6, -20.8, -4.0, 0, 7.6)
    box(5.0, 16.8, -2.0, 25.8, 0, 16.2, 1.0, 'hipped')
    box(16.0, 24.6, -15.4, 20.6, 0, 12.8)
    # The low links to the second building.
    box(24.6, 33.6, -18.4, -1.6, 0, 4.7)
    for o0, o1 in ((-25.0, -20.6), (0.0, 4.6), (25.0, 29.6)):
        box(28.6 if o0 else 24.6, 33.6, o0, o1, 0, 6.5)
    # The second building: four pitched ranges round a long court that a bridge crosses.
    box(33.6, 47.0, -27.2, 33.0, 0, 18.4, 3.8, 'hipped')
    box(57.0, 69.6, -27.2, 33.0, 0, 18.2, 3.6, 'hipped')
    box(40.0, 63.0, -27.2, -15.2, 0, 18.0, 3.4, 'gabled')
    box(40.0, 63.0, 21.4, 33.0, 0, 18.0, 3.4, 'gabled')
    box(47.0, 57.0, -15.2, 0.0, 0, 4.6)
    box(47.0, 57.0, 0.0, 7.0, 0, 6.8)
    box(47.0, 57.0, 14.4, 21.4, 0, 4.3)
    box(37.6, 43.4, -3.6, 7.6, 14.6, 20.4)
    # The third building, set askew at the back, one shallow roof; plant rooms where the two meet.
    ring([(69.6, -29.4), (78.0, -33.4), (93.0, 32.6), (69.6, 32.6)], 0, 17.4)
    ring([(76.0, -34.0), (100.2, -40.6), (117.8, 28.2), (91.2, 34.6)], 0, 18.6, 3.8, 'hipped')
    ring([(70.4, -18.0), (75.6, -18.0), (79.4, -4.0), (70.4, -4.0)], 17.4, 20.2)
    box(69.8, 81.0, 3.0, 15.4, 17.4, 19.4)
    box(80.2, 86.6, 15.4, 22.8, 17.4, 20.4)
    # Lower buildings against its north side.
    box(33.6, 57.6, -57.2, -39.4, 0, 17.0, 3.6, 'hipped')
    box(39.0, 57.4, -39.4, -27.2, 0, 6.6)
    box(-18.2, 22.8, -64.4, -40.8, 0, 4.0)
    ring([(80.0, -54.6), (92.0, -57.0), (97.6, -51.0), (99.8, -41.0), (86.0, -37.0), (88.0, -48.0), (82.0, -48.0)], 0, 7.4)
    outline = [(-32.0, 10.4), (-27.6, 10.4), (-27.6, 18.2), (-24.0, 18.2), (-24.0, 25.8), (-26.2, 25.8), (-26.2, 43.4), (28.6, 43.4),
               (28.6, 29.6), (33.6, 29.6), (33.6, 33.0), (90.0, 33.0), (91.2, 34.6), (117.8, 28.2), (100.2, -40.6), (97.6, -51.0),
               (92.0, -57.0), (80.0, -54.6), (82.0, -48.0), (88.0, -48.0), (86.0, -37.0), (69.6, -29.4), (57.6, -27.2), (57.6, -57.2),
               (33.6, -57.2), (33.6, -25.0), (28.6, -25.0), (28.6, -38.6), (22.8, -38.6), (22.8, -64.4), (-18.2, -64.4), (-18.2, -38.6),
               (-26.2, -38.6), (-26.2, -20.8), (-24.0, -20.8), (-24.0, -11.8), (-27.6, -11.8), (-27.6, -4.0), (-32.0, -4.0)]
    # Its mark: the long front with a pavilion at each end, the tall centre and its columned door.
    mark = ['....###....',
            '##.#####.##',
            '###########',
            '#.###.###.#',
            '#.#.#.#.#.#',
            '#.###.###.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '###########']
    # Seen from the terrace steps, towards the front: the camera looks east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 80, 'g': mark}
