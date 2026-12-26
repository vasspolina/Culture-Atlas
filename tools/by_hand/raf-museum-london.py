"""Royal Air Force Museum London, Colindale, on the old Hendon Aerodrome: six hangars round a lawn.

Hangars 3 and 4 are the historic hangars behind the white front with its rows of vaults (the museum opened in 1972); Hangar 5
(the Bomber Hall) is the two pyramid roofs beside them; Hangar 6 is the silver barrel; Hangar 1 is the former Battle of
Britain Hall in new cladding; Hangar 2 is the Grahame-White aircraft factory, with the watch office
joined to it. The workshops and Building 52 stand between them.
Measured: plan and heights are read from the Environment Agency's 1 m lidar surface model, which agrees with
OpenStreetMap's outlines to about 1 m. Hangar 6 is the exception: its bright metal sides return no laser light, so its width
is OpenStreetMap's and only its height (16 m) is measured. Shapes are from photographs on Geograph and Wikimedia Commons
(each hangar from the lawn or the car park, Hangar 6 inside and out) and the Esri satellite view. Estimated: the number of
small vaults along the west side, how high the glass wall under Hangar 6 stands, and the posts of the porch. The watch
office is drawn from the lidar alone. Names and dates: Wikipedia and OpenStreetMap. `along` runs with the white front to the east-north-east; `out` runs south across the lawn.
"""


def draw(h):
    s = h.site(76, 51.5989, -0.2386)
    t = h.site(105, 51.5989, -0.2386)      # Hangar 1
    n = h.site(90, 51.5989, -0.2386)       # Hangar 2 and the workshops: out is south
    p = []

    def add(ring, base, top, roof=0, shape='', face=None):
        p.append([[ring], base, top, roof, shape, face, 0])

    # The white front: five wide vaults over the upper floor, a row of small ones along the edge of the lower roof.
    add(s.box(-42.4, 22.6, 80.0, 101.6), 0, 7.4)
    add(s.box(-38.6, 20.4, 81.6, 96.4), 7.4, 10.0)
    for i in range(5):
        a = -38.6 + i * 11.8
        add(s.box(a + 0.3, a + 11.5, 81.6, 96.4), 10.0, 12.4, 2.4, 'round', 76)
    for i in range(13):
        a = -42.0 + i * 4.93
        if not 5 <= i <= 6:
            add(s.box(a + 0.2, a + 4.6, 96.4, 101.6), 7.4, 8.8, 1.4, 'round', 76)
    # The entrance porch: three red vaults on tall posts.
    for i in range(3):
        a = -16.4 + i * 3.4
        add(s.box(a, a + 3.2, 98.0, 107.4), 7.2, 8.9, 1.5, 'round', 76)
    for i in range(4):
        a = -16.6 + i * 3.4
        add(s.box(a, a + 0.5, 106.4, 107.0), 0, 7.2)
    # Hangars 3 and 4: two pairs of long shallow roofs, and a flat hall between them.
    add(s.ring([(-32.6, -57.0), (-6.2, -57.0), (-8.0, -3.0), (-34.0, -3.0)]), 0, 9.4, 2.4, 'gabled')
    add(s.ring([(-6.2, -57.0), (21.6, -57.0), (19.4, -3.0), (-8.0, -3.0)]), 0, 9.4, 2.4, 'gabled')
    add(s.ring([(-34.0, -3.0), (19.6, -3.0), (18.2, 23.4), (-35.0, 23.4)]), 0, 8.4)
    add(s.ring([(-35.0, 23.4), (-9.0, 23.4), (-11.0, 80.0), (-36.6, 80.0)]), 0, 9.6, 2.4, 'gabled')
    add(s.ring([(-9.0, 23.4), (17.6, 23.4), (15.4, 80.0), (-11.0, 80.0)]), 0, 9.5, 2.4, 'gabled')
    add(s.ring([(-29.0, -70.2), (26.4, -68.4), (24.0, -57.0), (-29.0, -57.0)]), 0, 6.9)
    # The two-storey range along their west side, stepping in and out, each bay under its own small vault.
    for a0, a1, o0, o1, k in ((-46.4, -31.6, -63.4, -35.6, 6), (-41.6, -32.4, -35.6, -14.4, 4), (-48.4, -33.4, -14.4, 26.8, 8),
                              (-44.0, -34.6, 26.8, 60.6, 7), (-50.6, -35.8, 60.6, 76.0, 3)):
        w = (o1 - o0) / k
        for i in range(k):
            add(s.box(a0, a1, o0 + i * w, o0 + (i + 1) * w), 0, 8.8, 1.5, 'round', 166)
    # Hangar 5: two low walls under great pyramid roofs, each with a ridged lantern, and a lower hall between.
    for ring, a, o in (([(23.5, -57.0), (70.0, -53.8), (67.9, 0.5), (20.9, -1.0)], 45.0, -27.2),
                       ([(19.4, 21.4), (68.9, 25.2), (66.5, 80.4), (17.0, 80.4)], 43.0, 51.6)):
        add(s.ring(ring), 0, 17.0, 8.6, 'pyramidal')
        add(s.box(a - 3.2, a + 3.2, o - 5.4, o + 5.4), 14.6, 20.2, 2.6, 'gabled')
    add(s.ring([(20.6, -1.0), (66.6, 0.4), (65.4, 25.0), (19.4, 21.4)]), 0, 11.3, 2.4, 'hipped')
    # Hangar 6: one long silver barrel over a low glass wall.
    add(s.ring([(23.3, 108.9), (51.0, 109.6), (47.9, 188.0), (20.2, 187.4)]), 0, 16.2, 13.2, 'round')
    # Hangar 1: a long shed with a shallow roof, a canopy on the side to the lawn.
    add(t.box(-118.0, 1.6, 184.6, 220.6), 0, 12.1, 2.5, 'gabled')
    add(t.box(-62.0, -17.0, 180.2, 184.6), 3.0, 3.7)
    add(t.box(-62.0, -17.0, 183.8, 184.6), 0, 3.0)
    # Hangar 2: four ridges over the factory, a barrel-roofed bay, and the watch office.
    for i in range(4):
        x = 29.6 + i * 10.6
        add(n.box(x, x + 10.6, 277.4, 309.4), 0, 11.9, 3.2, 'gabled')
    add(n.box(15.0, 29.6, 277.4, 308.6), 0, 8.8, 3.2, 'round', 180)
    add(n.box(-5.8, 15.0, 268.4, 277.4), 0, 7.0)
    add(n.box(-5.8, 15.0, 277.4, 308.6), 0, 4.8)
    add(n.box(2.4, 8.4, 274.6, 281.2), 0, 11.0)
    # The workshops and Building 52, brick sheds with small parallel roofs.
    add(n.box(12.0, 21.6, 208.8, 243.6), 0, 7.4, 2.2, 'gabled')
    add(n.box(21.6, 41.0, 208.8, 218.0), 0, 6.3, 1.6, 'gabled')
    add(n.box(21.6, 41.0, 218.0, 227.0), 0, 6.3, 1.6, 'gabled')
    add(n.box(54.4, 77.4, 210.0, 218.0), 0, 6.4, 1.6, 'gabled')
    add(n.box(54.4, 77.4, 218.0, 227.0), 0, 6.8, 1.8, 'gabled')
    outline = [s.ring([(-42.4, 101.6), (22.6, 101.6), (22.6, 80.4), (66.5, 80.4), (70.0, -53.8), (26.0, -57.0), (26.4, -68.4), (-29.0, -70.2),
                       (-31.6, -63.4), (-46.4, -63.4), (-46.4, -35.6), (-41.6, -35.6), (-41.6, -14.4), (-48.4, -14.4), (-48.4, 26.8),
                       (-44.0, 26.8), (-44.0, 60.6), (-50.6, 60.6), (-50.6, 76.0), (-42.4, 76.0)]),
               s.ring([(23.3, 108.9), (51.0, 109.6), (47.9, 188.0), (20.2, 187.4)]),
               t.box(-118.0, 1.6, 184.6, 220.6),
               n.box(-5.8, 72.0, 268.4, 309.4),
               n.ring([(12.0, 208.8), (41.0, 208.8), (41.0, 227.0), (21.6, 227.0), (21.6, 243.6), (12.0, 243.6)]),
               n.box(54.4, 77.4, 210.0, 227.0)]
    # Its mark: the white front, big vaults over small ones over tall posts.
    mark = ['.##..#..##.',
            '####.#.####',
            '#..#####..#',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the lawn, the white front between Hangar 1 and Hangar 6: the camera looks north-north-west.
    return {'o': outline, 'p': p, 'v': 346, 'g': mark}
