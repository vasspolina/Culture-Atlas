"""Hereford Museum and Art Gallery (the former public library and museum), Broad Street, Hereford.

A front of 1874 by F. R. Kempson (listing entry): three tall storeys under a steep slate roof with three gabled dormers over the
cornice, and two long hipped ranges one behind the other on the narrow plot at the back. The museum has been closed since July 2023;
in August 2026 the council's page said the rebuilding had not started and that the planned upper floor was dropped, so the
building is drawn as it stands.

Seen: two photographs of the front (British Listed Buildings, Britain Express), satellite picture. Measured in the Environment
Agency's 1 m lidar, above the pavement: front eaves about 13.9 m, ridge 17.7, dormers 16.7; back ranges 13 at the eaves and 17 at the ridge;
link 12.4; side strip 7.2. The front is about 15 m wide in the lidar, wider than OpenStreetMap's 11 m, and that agrees with the
photographs; OpenStreetMap gives the line of the street and the back. Estimated: the dormers' width, the link's roof (the lidar shows
several small roofs there). The buildings on both sides are not the museum's.

Frame: h.site(351.5) at 52.054773, -2.717719: `along` runs north up Broad Street, `out` east to the street, in metres.
"""


def draw(h):
    s = h.site(351.5, 52.054773, -2.717719)
    P, b = h.part, s.box

    def roof(ring, base, eaves, ridge, down, shape):
        q = P(ring, base, ridge, round(ridge - eaves, 2), shape)
        q[5] = down
        return q

    p = [roof(b(-9.6, 5.2, 15, 23.7), 0, 13.9, 17.7, 81.5, 'hipped'), P(b(-7.8, 4.7, 9.6, 15), 0, 12.4),
         roof(b(-6.3, 4.4, -6.2, 9.6), 0, 13, 17, 81.5, 'hipped'), P(b(-8.6, -6.3, -6.2, 9), 0, 7.2),
         roof(b(-8.6, 4.2, -24.2, -6.2), 0, 12.8, 17.1, 351.5, 'hipped')]
    p[2][5] = p[4][5] = 351.5                             # ridge runs with `out`
    for a in (-6.3, -2.2, 1.9):
        p.append(roof(b(a - 1.3, a + 1.3, 19.6, 23.6), 13.9, 14.9, 16.7, 351.5, 'gabled'))
    o = [(-9.6, 23.7), (5.2, 23.7), (5.2, 15), (4.7, 15), (4.7, 9.6), (4.4, 9.6), (4.2, -6.2), (4.2, -24.2), (-8.6, -24.2), (-8.6, 9.6), (-7.8, 9.6), (-7.8, 15), (-9.6, 15)]
    return {'o': [s.ring(o)], 'p': p, 'v': 268, 'g': [
        '..#..#..#..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#..#...#..#',
        '#..#...#..#',
        '###########']}
