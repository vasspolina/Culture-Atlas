"""Ho Chi Minh Museum, 19 Ngoc Ha, Ba Dinh, Hanoi (Soviet architect Garol Isakovich; built late 1980s, opened 19 May 1990).

The white "lotus" behind the mausoleum (which is a separate building, not drawn here). Sources: four photographs of the
main front on Wikimedia Commons ("Ho Chi Minh Museum - Hanoi, Vietnam - DSC03496.JPG", "Ho Chi Minh Museum 2025.jpg",
"Bao tang Ho Chi Minh.JPG", "Ho Chi Minh Museum - Hanoi - Vietnam - 01.JPG") and OpenStreetMap's detailed mapping of the
building (way 37629143 and its parts, heights 16 to 20 m). The plan is OpenStreetMap's, and it is cleanly symmetric:
a square set corner-on, its four corners cut off by arms 13.4 m wide that reach 46.7 m from the middle; each arm ends in
a tall panel raised on piers over a doorway (the main one, with the hammer-and-sickle relief and the stairs, faces
east-south-east, where OpenStreetMap puts the main entrance). Between the arms the four walls lean outward as they rise,
the "petals": a recessed, glazed ground floor, a ledge at about 8.5 m, then the sloping white skin to the roof edge,
with pointed blades standing in front of it. Published: the opening date; about 20 m high (travel guides; OpenStreetMap
19-20 m). Estimated from the photographs: the ledge 8.5 m, the panels 8.5 to 20 m, the walls' lean (about 6.5 m out
across the diagonal), the blades (six to a wall, to 13 m) and the stairs.
`along` runs from the middle towards the north-north-east arm (bearing 11.2); `out` runs towards the main front;
both are measured from the middle of the plan.
"""


def draw(h):
    s0 = h.site(11.2)
    lon, lat = s0.at(0.0, -0.2)
    s = h.site(11.2, lat, lon)
    part = h.part
    w = 6.7          # half the width of an arm
    tip = 46.7       # how far each arm reaches

    def octagon(k):
        """The corner-on square |along| + |out| = k, cut square where it meets the arms."""
        return s.ring([(k - w, -w), (k - w, w), (w, k - w), (-w, k - w), (-(k - w), w), (-(k - w), -w), (-w, -(k - w)),
                       (w, -(k - w))])

    def arm(a0, a1, o0, o1, d):
        """A box on one of the four arms: d = 0 north, 1 east (the front), 2 south, 3 west; a runs outward from the middle."""
        return [s.box(a0, a1, o0, o1), s.box(-o1, -o0, a0, a1), s.box(-a1, -a0, -o1, -o0), s.box(o0, o1, -a1, -a0)][d]

    p = []
    # The body: the corner-on square behind its walls, to the flat roof.
    p.append(part(octagon(41.0), 0, 18.0))
    # The petals: a ledge over the recessed ground floor, then the white skin leaning out in four steps to the roof edge.
    p.append(part(octagon(45.5), 8.5, 9.5))
    z = 9.5
    for k in (46.5, 48.0, 49.3, 50.5):
        p.append(part(octagon(k), z, z + 2.1))
        z += 2.1
    # The middle: an octagonal hall a little higher than the rest, and the cross of roofs that runs out to the arms.
    p.append(part(s.ring([(11, -6.6), (11, 6.4), (6.2, 11.1), (-6.3, 11.1), (-11.2, 6.3), (-11.2, -6.6), (-6.3, -11.3),
                          (6.2, -11.3)]), 0, 20.0))
    p.append(part(s.box(-20, 20, -w, w), 0, 19.5))
    p.append(part(s.box(-w, w, -20, 20), 0, 19.5))
    for d in range(4):
        # Each arm: a tall block, then the panel standing forward on piers, with the doorway under it.
        p.append(part(arm(19.8, 36.6, -w, w, d), 0, 19.0))
        p.append(part(arm(36.6, tip, -w, w, d), 8.5, 20.0))
        p.append(part(arm(36.6, 43.5, -5.6, 5.6, d), 0, 8.5))
    # The stairs up to the main door, under the relief.
    p.append(part(s.box(-9.5, 9.5, tip, 50.5), 0, 2.2))
    p.append(part(s.box(-11.0, 11.0, 50.5, 54.0), 0, 1.0))
    # The blades: six to each wall, pointed, standing in front of the glazed ground floor and rising into the skin.
    r = 0.5 ** 0.5
    for qa, qo in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        ta, to = qa * r, -qo * r           # along the wall
        na, no = qa * r, qo * r            # square to the wall, outward
        for i in range(6):
            t = (i + 0.5) / 6
            k = 41.0
            a = qa * (w + t * (k - 2 * w))
            o = qo * (k - w - t * (k - 2 * w))
            pts = [(a - 0.5 * ta, o - 0.5 * to), (a + 0.5 * ta, o + 0.5 * to),
                   (a + 0.5 * ta + 4.6 * na, o + 0.5 * to + 4.6 * no), (a - 0.5 * ta + 4.6 * na, o - 0.5 * to + 4.6 * no)]
            p.append(part(s.ring(pts), 0, 13.0, 5.0, 'pyramidal'))
    # The ground it covers: the square between the arms at the roof edge, and the four arms.
    k = 50.5
    o = s.ring([(tip, -w), (tip, w), (k - w, w), (w, k - w), (w, tip), (-w, tip), (-w, k - w), (-(k - w), w), (-tip, w),
                (-tip, -w), (-(k - w), -w), (-w, -(k - w)), (-w, -tip), (w, -tip), (w, -(k - w)), (k - w, -w)])
    # Its mark: the main front, the relief panel above the wings that fall away to each side, blades under the ledge.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '###.....###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the forecourt, as in the photographs: the camera looks west-north-west at the main front.
    return {'o': [o], 'p': p, 'v': 281, 'g': mark}
