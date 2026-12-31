"""224 West 57th Street, New York: the Demarest and Peerless buildings (Francis H. Kimball, 1909), Open Society Foundations.

Plan and height: OpenStreetMap's outline, from the city's own survey, 36.5 m to the roof.
From the landmark report (LP-2082, 2000), the 1909 floor plan and photographs (Commons, "Demarest Peerless Building"): five
sections of three windows on each street, the cut corner of two, the two-storey shop fronts between piers, the round heads of
the ninth floor, the pediments and parapets, the bay window on Broadway, the tower over the east wing.
Estimated: storey heights, scaled from the photographs; the tower's depth, its distance from 57th Street and its height (49 m),
worked out from two photographs that only show its top. The south and east walls are drawn plain.
`along` is metres east of the pin, `out` metres south of it.
"""

FLOORS = (10.8, 14.6, 18.2, 21.8, 25.4, 29.1, 32.4)       # the sills of floors three to nine


def draw(h):
    s = h.site(90, 40.765906, -73.981488)
    part = h.part
    plan = [(-23.7, 22.8), (-18.4, -15.3), (-15.2, -16.5), (19.4, 2.6), (2.7, 33.0), (2.3, 33.7), (-8.9, 27.5), (-9.9, 29.3), (-16.8, 26.1)]
    mid = (-5, 10)
    broadway, corner, street = s.front(plan[1], plan[0], mid), s.front(plan[1], plan[2], mid), s.front(plan[2], plan[3], mid)
    p = [part(s.ring(plan), 0, 10), part(s.ring(plan), 10, 34.6)]
    def group(front, a, b, crown, bay=False):
        """One section of three windows. crown: 'pediment', 'flat' or 'parapet'."""
        def on(c, d, out, low, high, back=0):
            p.append(part(front(c, d, back, out), low, high))
        w = b - a
        on(a + 0.75, b - 0.75, 0.12, 0.6, 5.7)                                   # the shop front and the windows over it
        on(a + 0.75, b - 0.75, 0.3, 5.7, 6.5)
        for i in range(3):
            c = a + 0.9 + (w - 1.8) * i / 3
            on(c + 0.1, c + (w - 1.8) / 3 - 0.1, 0.12, 6.6, 9.4)
        on(a, b, 0.6, 9.6, 10.2)
        on(a + 0.7, b - 0.7, 0.35, 14.0, 14.3)
        peer = crown == 'parapet'
        for n, z in enumerate(FLOORS):
            if bay and n in (2, 3, 4):
                continue
            small = 4 if crown == 'pediment' and n == 6 else 3
            step = (w - 1.6) / small
            half = 0.62 if small == 3 else 0.45
            for i in range(small):
                x = a + 0.8 + step * (i + 0.5)
                if n == 6 and not (peer and not bay) or peer and n in (0, 5):
                    on(x - half, x + half, 0.14, z, z + 1.4)
                    on(x - half * 0.72, x + half * 0.72, 0.14, z + 1.4, z + 1.85)
                else:
                    on(x - half, x + half, 0.14, z, z + (1.5 if peer and n == 6 else 2.3))
        if not peer:
            on(a + 0.6, b - 0.6, 0.6, 31.6, 32.0)
        if crown == 'pediment':
            for c in (a + 0.6, b - 0.6):
                p.append(s.slope((front.at(c, -0.6), front.at(c, 0.3)), (front.at((a + b) / 2, -0.6), front.at((a + b) / 2, 0.3)), 34.6, 36.4))
        else:
            on(a + 0.6, b - 0.6, 0.45, 34.6, 35.1 if crown == 'flat' else 35.9, -0.6)
        if bay:
            c, d = a + 1.0, b - 1.0
            for z0, z1, k in ((16.6, 17.2, 0.5), (17.2, 17.8, 0.8)):
                on(c + 0.9, d - 0.9, k, z0, z1)
            def bow(low, high, out):
                p.append(part(s.ring([front.at(c, 0), front.at(c + 1, out), front.at(d - 1, out), front.at(d, 0)]), low, high))
            bow(17.8, 28.6, 1.1)
            bow(28.6, 29.0, 1.35)
            face = d - c - 2
            for z in (18.6, 22.0, 25.4):
                for i in range(3):
                    p.append(part(front(c + 1.1 + face * i / 3, c + 0.9 + face * (i + 1) / 3, 1.1, 1.22), z, z + 2.3))
    def pier(front, x, top, half=0.55):
        p.append(part(front(x - half, x + half, 0, 0.45), 0, top))
    crowns = {street: ('pediment', 'flat', 'flat', 'pediment', 'parapet'), broadway: ('pediment', 'pediment', 'parapet', 'parapet', 'parapet')}
    for front, tops in crowns.items():
        w = front.long / 5
        for i, crown in enumerate(tops):
            group(front, w * i, w * (i + 1), crown, front is broadway and i == 3)
        for i in range(6):
            pier(front, min(max(w * i, 0.55), front.long - 0.55), 37.0 if i == 0 else 35.8)
    # The corner: the door between two piers, a pair of windows on every floor.
    x = corner.long / 2
    p.append(part(corner(0, 2 * x, 0, 0.6), 9.6, 10.2))
    p.append(part(corner(x - 0.95, x + 0.95, 0, 0.2), 0.3, 4.4))
    p.append(part(corner(x - 1.3, x + 1.3, 0, 0.5), 4.6, 5.8))
    p.append(part(corner(x - 0.95, x + 0.95, 0, 0.2), 6.2, 9.2))
    p.append(part(corner(0.2, 2 * x - 0.2, 0, 0.35), 14.0, 14.3))
    p.append(part(corner(0.2, 2 * x - 0.2, 0, 0.5), 28.1, 28.6))
    for z in FLOORS:
        for e in (-1, 1):
            p.append(part(corner(x + e * 0.65 - 0.42, x + e * 0.65 + 0.42, 0, 0.14), z, z + 2.2))
    p.append(part(corner(0.3, 2 * x - 0.3, -0.6, 0.3), 34.6, 36.3))
    # The tenth floor and the tower over the east wing.
    wing = street.long
    p.append(part(street(wing - 7.5, wing - 0.2, -34, -9), 34.6, 38.9))
    def tower(a, b, c, d, low, high):
        p.append(part(street(wing - a, wing - b, c, d), low, high))
    tower(7.5, 0.2, -20, -10, 38.9, 46.8)
    tower(7.8, -0.1, -20.3, -9.7, 46.8, 47.4)
    tower(7.5, 0.2, -20, -10, 47.4, 49)
    for a in (5.5, 2.2):
        tower(a + 1.1, a - 1.1, -10, -9.85, 40, 44.6)
        tower(a + 0.75, a - 0.75, -10, -9.85, 44.6, 45.4)
    for c in (-18, -15, -12):
        tower(7.65, 7.5, c - 0.9, c + 0.9, 40, 44.6)
    mark = ['..#.....#..',
            '.###.#.###.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#...#..#',
            '#..#...#..#']
    return {'o': [s.ring(plan)], 'p': p, 'v': 155, 'g': mark}
