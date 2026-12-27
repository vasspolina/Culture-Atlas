"""National Centre for the Performing Arts, Nariman Point, Mumbai: the Tata Theatre behind its long wall (Philip Johnson
with Patell Batliwala; 1980), the Jamshed Bhabha Theatre (1999), the Experimental Theatre and the teaching block.

From a photograph of the new Tata Theatre taken from a tower to the east (tata.com), four photographs of the garden
fronts and a section of the Jamshed Bhabha Theatre in student case studies (SlideShare), and the Esri aerial. The
outlines are OpenStreetMap's, which fit the aerial. The Jamshed Bhabha Theatre's heights are scaled from the section over
its mapped length of 83.5 m: hall 19.6 m, foyer 20.5 m, stage tower 25.6 m. The Tata Theatre's, 14 m at the wall, are
scaled from the photograph and agree with the 15 m a case study gives. The Experimental Theatre (10 m) and the teaching
block (12 m) were seen only from above, and theirs come from the length of their shadows; so is the seaward side of both
theatres an estimate. The private apartment tower on the same ground is left out.
Positions are metres east and north of 18.9253, 72.8197657; in the Jamshed Bhabha Theatre `a` runs along its axis from
foyer to stage (bearing 39.7) and `w` across it, away from the garden.
"""
import math


def draw(h):
    lat, lon = 18.9253, 72.8197657
    k = math.cos(math.radians(lat)) * 111320
    ll = lambda pts: [[round(lon + e / k, 6), round(lat + n / 111320, 6)] for e, n in pts + pts[:1]]
    p = []

    def add(pts, base, top):
        p.append(h.part(ll(pts), base, top))

    # --- The Tata Theatre. Its wall: a deep white band, carried out past the brick at both ends.
    b = (-0.187, 0.9824)       # along the wall, northwards
    wall = lambda a, o: (-29.6 + a * b[0] + o * b[1], -55.6 + a * b[1] - o * b[0])
    box = lambda a0, a1, o0, o1: [wall(a0, o0), wall(a1, o0), wall(a1, o1), wall(a0, o1)]
    add([wall(0, 0), wall(137.2, 0), (-62, 71.9), (-55.5, 30), (-46.5, -27), (-40.7, -46.9)], 9.5, 14.0)
    add([wall(8, -1.2), wall(128, -1.2), (-59.0, 64), (-54.5, 30), (-45.5, -27), (-39.5, -44)], 0, 9.5)
    # Behind it the fan of the auditorium, its roof lifted in the middle, and the lower dressing rooms towards the sea.
    fan = [(-57.5, 44), (-65.5, 34.2), (-84.9, 33.4), (-90.9, 31.1), (-85.8, 17.7), (-89.5, 11), (-60, -13), (-49, -15)]
    add(fan, 0, 13.0)
    add([(-65, 33), (-87.6, 31), (-85, 14), (-65, -8), (-50, -5)], 13.0, 16.5)
    add([(-89.5, 11), (-97, 4.5), (-65.3, -21.1), (-60.6, -15.3), (-47.5, -25.1), (-46, -15), (-60, -13)], 0, 8.0)
    add([(-57, -18), (-61.3, -23.8), (-51.9, -30.9), (-47.5, -25.1)], 0, 6.0)
    # The entrance: a white box lifted off the garden, with steps going up behind its sloping side.
    add(box(66, 80, 0, 9), 2.6, 7.6)
    add(box(67, 79, 0, 5), 0, 2.6)
    for i in range(4):
        add(box(80 + 4 * i, 84 + 4 * i, 0, 6), 0, 5.6 - 1.3 * i)

    # --- The Jamshed Bhabha Theatre.
    t = math.radians(39.7)
    u, v = (math.sin(t), math.cos(t)), (math.cos(t), -math.sin(t))
    j = lambda a, w: (-15.9 + a * u[0] + w * v[0], -27.1 + a * u[1] + w * v[1])
    jb = lambda a0, a1, w0, w1: [j(a0, w0), j(a1, w0), j(a1, w1), j(a0, w1)]
    add(jb(34, 60.5, 8, 43.9), 0, 25.6)
    add(jb(36.5, 58, 14, 38), 25.6, 26.6)
    add([j(2, 8), j(34, 8), j(34, 42), j(2, 42)], 0, 19.6)
    # The garden front: a blank wall, the foyer's deep balcony, a wall of louvres over a glazed ground floor.
    add(jb(27, 45, 0, 8), 0, 20.5)
    add(jb(17, 27, 0, 8), 0, 9.0)
    add(jb(17, 27, 5, 8), 9.0, 15.5)
    add(jb(17, 27, 0, 8), 15.5, 20.5)
    add(jb(0, 17, 1.8, 8), 0, 7.5)
    add(jb(0, 17, 0, 8), 7.5, 20.5)
    # The foyer end towards the sea, with the splayed wall at the garden's corner and the low entrance beyond.
    add([j(0, 0), j(2, 0), j(2, 42), j(-7.3, 42), j(-22.9, 33.2), j(-22, 19.2)], 0, 20.5)
    add([(-20.6, -26.5), (-15.9, -27.1), j(-22, 19.2)], 0, 20.5)
    add([j(-22, 19.2), j(-28.6, 19.1), j(-28.8, 32.9), j(-22.9, 33.2)], 0, 5.3)
    add(jb(2, 49, 42, 51), 0, 11.0)
    add([j(-7.3, 42), j(2, 42), j(2, 51), j(-7.3, 50.9)], 0, 11.0)

    # --- The Experimental Theatre and the teaching block, plain boxes.
    exp = [(26.4, 39.3), (32.1, 34.7), (35.8, 39.2), (41.3, 34.7), (40.1, 33.3), (44.9, 29.4), (42.7, 26.6), (61.5, 11.3), (50.6, -2.2), (26.4, 17.5),
           (21.3, 11.3), (14.9, 16.5), (18.5, 20.9), (14.3, 24.3)]
    add(exp, 0, 10.0)
    block = [(105.6, 53.3), (117.7, 43.2), (73.9, -9.5), (61.7, 0.7)]
    add(block, 0, 12.0)
    tata = [(-62.0, 71.9), (-55.0, 79.6), (-49.7, 48.5), (-29.6, -55.6), (-40.7, -46.9), (-45.3, -26.8), (-47.5, -25.1), (-51.9, -30.9), (-61.3, -23.8),
            (-57.0, -18.0), (-60.6, -15.3), (-65.3, -21.1), (-97.0, 4.5), (-85.8, 17.7), (-90.9, 31.1), (-84.9, 33.4), (-65.5, 34.2), (-57.5, 44.0)]
    jbt = [(-20.6, -26.5), (-15.9, -27.1), (12.8, 7.5), (19.0, 2.3), (28.9, 14.3), (56.5, -8.6), (49.2, -17.4), (54.7, -21.9), (18.6, -65.3), (-5.0, -66.0),
           (-9.0, -70.3), (-19.5, -61.3), (-15.2, -56.3)]
    # The Tata Theatre from the garden side: the long white band over brick, the roof above it, the lifted entrance.
    mark = ['....###....',
            '..#######..',
            '###########',
            '###########',
            '...........',
            '.##.####.#.',
            '.##.#..#.#.',
            '.##.####.#.']
    return {'o': [ll(tata), ll(jbt), ll(exp), ll(block)], 'p': p, 'v': 205, 'g': mark}
