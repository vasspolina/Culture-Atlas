"""Musée de l'Air et de l'Espace, Le Bourget: the old airport terminal (Georges Labro, 1937) and the museum's halls.

Drawn: the terminal, 233 m long, with its control tower on the airfield side; the exhibition halls south of it; the
Concorde hall, the 1939-1945 hall and the round Normandie-Niemen building on the apron; and the two Ariane rockets that
stand among them, which are what is seen above the roofs from the road. The parked aircraft are left out, as is the long
hangar across the road (outside the museum's boundary on OpenStreetMap).

Measured: positions from the IGN aerial photograph and OpenStreetMap; the heights of the buildings from IGN's open lidar
surface model (LiDAR HD). The rockets are missing from the lidar: their places and heights (Ariane 1, 47 m; Ariane 5, 55 m)
are OpenStreetMap's, and their thickness (3.8 m; 5.4 m with boosters of 3 m) is that of the real launchers. Seen in
photographs (Wikimedia Commons): the road side with the rockets behind, and the sculpted pylon at the middle of the
terminal. The airfield side was seen only from above. Estimated: the warped roof of the Concorde hall, drawn as five
sloping strips, and the length of the rockets' noses and boosters.

`along` runs north-north-east with the terminal, `out` east-south-east to the road. The terminal is at along 12 to 247.
"""


def draw(h):
    s = h.site(29.6, 48.947459, 2.434906)
    part, box = h.part, s.box
    p = []

    def turned(ring, base, top, roof, shape, bearing):
        q = part(ring, base, top, roof, shape)
        q[5] = bearing
        p.append(q)

    # The terminal: the long hall, the porch on the road, the lower building on the apron, the taller middle.
    p.append(part(box(12, 247, 3, 28), 0, 13.2, 1.6, 'gabled'))
    p.append(part(box(12, 247, -1, 3), 0, 7.6))
    p.append(part(box(12, 247, 28, 31), 0, 3.3))
    p.append(part(box(14, 103, -31, -1), 0, 4.2))
    p.append(part(box(133, 234, -29, -1), 0, 4.4))
    p.append(part(box(7, 18, -24, 4), 0, 7.0))
    p.append(part(box(97, 141, -4, 29), 0, 12.6))
    p.append(part(box(101, 136, 3, 29), 12.6, 13.6))
    p.append(part(box(111, 125, -2, 27), 12.6, 14.1))
    p.append(part(box(113.5, 122.5, 27, 34), 0, 14.2))
    # The control tower: a round-ended shaft with the lookout on top, and the curved low building at its foot.
    p.append(part(s.ring([(108, -2), (108, -18), (110, -23), (114, -26.5), (118, -27.5), (122, -26.5), (126, -23), (128, -18), (128, -2)]), 0, 5))
    p.append(part(s.circle(118, -11, 5.7, 24), 0, 17.5))
    p.append(part(s.circle(118, -8.5, 3.6, 20), 17.5, 19.4))
    # The entrance link and the halls to the south: a high hall, then two under wide gables with a flat link between.
    p.append(part(box(-6, 20, 10, 38), 0, 3.6))
    hall = s.ring([(-98, 7), (-5, 8), (-5, 56), (-22, 50), (-98, 50)])
    p.append(part(hall, 0, 15.6))
    p.append(part(box(-113, -98, 5, 50), 0, 16.0))
    turned(box(-148.5, -113, 5, 49), 0, 13.8, 4.4, 'gabled', 29.6)
    turned(box(-204, -168, 5, 49), 0, 13.8, 4.0, 'gabled', 29.6)
    p.append(part(box(-168.5, -148.5, 1, 57), 0, 8.0))
    p.append(part(box(-212, -204, 5, 57), 0, 4.0))
    p.append(part(box(-204, -168.5, 49, 57), 0, 4.8))
    p.append(part(box(-148.5, -15, 49, 57), 0, 4.8))
    # Hall 1939-1945: a tent roof in one curve.
    turned(box(-118, -68, -71, -19), 0, 12.9, 5.0, 'round', 119.6)
    # The Concorde hall: its roof twists, high to the road at one end and high to the apron at the other.
    for i, (road, apron) in enumerate(((14.2, 8.6), (13.6, 10.4), (11, 11), (10.6, 14.4), (8.8, 15.6))):
        a0 = -226.5 + i * 20.2
        low, top = min(road, apron), max(road, apron)
        if top - low < 0.5:
            p.append(part(box(a0, a0 + 20.2, -56, -20), 0, 13.0, 2.4, 'round'))
        else:
            turned(box(a0, a0 + 20.2, -56, -20), 0, top, top - low, 'skillion', 299.6 if road > apron else 119.6)
    # Espace Normandie-Niemen, the round former restaurant.
    p.append(part(s.circle(-24, -14.5, 12.5, 16), 0, 5.6))
    p.append(part(s.circle(-34.5, -9.5, 5.5, 16), 0, 6.9))
    # Ariane 1 and Ariane 5.
    p.append(part(s.circle(-64, -43.7, 1.9, 14), 0, 40))
    p.append(part(s.circle(-64, -43.7, 1.9, 14), 40, 47, 6, 'cone'))
    a, o = -26.2, -64.9
    p.append(part(s.circle(a, o, 2.7, 16), 0, 47))
    p.append(part(s.circle(a, o, 2.7, 16), 47, 55, 8, 'dome'))
    for d in (-4.4, 4.4):
        p.append(part(s.circle(a + d, o, 1.5, 12), 0, 31, 4, 'cone'))

    outline = [
        s.ring([(7, -24), (14, -24), (14, -31), (103, -31), (108, -18), (110, -23), (114, -26.5), (118, -27.5), (122, -26.5), (126, -23), (128, -18),
                (133, -29), (234, -29), (234, -1), (247, -1), (247, 31), (122.5, 31), (122.5, 34), (113.5, 34), (113.5, 31), (20, 31), (20, 38),
                (-5, 38), (-5, 56), (-212, 57), (-212, 5), (-168.5, 5), (-168.5, 1), (-148.5, 1), (-148.5, 5), (7, 8)]),
        box(-118, -68, -71, -19), box(-226.5, -125.5, -56, -20), s.circle(-24, -14.5, 12.5, 16), s.circle(-34.5, -9.5, 5.5, 16)]
    # Its mark: the rocket with its two boosters over the terminal's long front.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '..#.###.#..',
            '..#.###.#..',
            '..#.###.#..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From the road, west-north-west across the halls to the rockets.
    return {'o': outline, 'p': p, 'v': 300, 'g': mark}
