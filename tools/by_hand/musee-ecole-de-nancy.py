"""Musee de l'Ecole de Nancy, Nancy: the former house of Eugene Corbin in its garden: a long two-storey wing with a tiled roof along
the north of the garden, a link, a gabled block, and a pavilion with a slate mansard roof on rue du Sergent Blandan, with a low
range and its glazed canopy on the garden side.

Measured: the plan, OpenStreetMap's outline, which agrees with IGN's aerial and the cadastre within a metre; every height, from IGN's
LiDAR HD surface. Long wing: eaves 10 m, ridge 13.3. Link 8.6 and 4.4. Gabled block: 8.4 to 11. Pavilion: cornice 8.8, break of the
roof 12, top 13.7. Low range 4.
Seen: the south side of the long wing and the garden side of the pavilion (the museum's own site), the street front (Panoramax).
Estimated: the width of the canopy and the inset of the mansard. The pavilion's balcony and dormers, and the small round aquarium that
stands on its own in the garden about 60 m to the south, are left out.

`along` runs from the garden end to the street (bearing 64), `out` runs south-south-east, into the garden.
"""


def draw(h):
    B = 64
    s = h.site(B, 48.6805, 6.16595)
    b, r, part = s.box, s.ring, h.part

    def slope(pts, eave, ridge, down):
        q = part(r(pts), eave, ridge, ridge - eave, 'skillion')
        q[5] = down % 360
        return q

    R, X, C = -3.4, 4.8, 24.9
    p = [  # long wing
         part(r([(-14.2, -8.5), (X, -8.2), (X, 2.4), (-18.3, 2.5), (-18.3, -5.4), (-14.2, -5.4)]), 0, 10),
         slope([(-14.2, -8.5), (X, -8.2), (X, R), (-14.2, R)], 10, 13.3, B - 90),
         slope([(-18.3, R), (X, R), (X, 2.4), (-18.3, 2.5)], 10, 13.3, B + 90),
         slope([(-18.3, -5.4), (-14.2, -5.4), (-14.2, R), (-18.3, R)], 12, 13.3, B - 90),
         part(b(-18.3, -14.2, -5.4, R), 10, 12),
         # link
         part(b(X, 10.6, -8.1, -3), 0, 4.4),
         part(b(X, 10.6, -3, 1.8), 0, 8.6),
         # gabled block
         part(b(10.6, 13.6, -8, 1.8), 0, 7.7),
         part(b(13.6, C, -7.9, 1.8), 0, 8.4),
         slope([(13.6, -7.9), (19.3, -7.9), (19.3, 1.8), (13.6, 1.8)], 8.4, 11, B + 180),
         part(b(19.3, C, -7.9, 1.8), 8.4, 8.9),
         slope([(19.3, -7.9), (C, -7.9), (C, 1.8), (19.3, 1.8)], 8.9, 11, B),
         # street pavilion
         part(r([(14.9, 1.8), (26, 1.8), (24.8, 11), (14.9, 10.9)]), 0, 8.8),
         part(r([(15.4, 1.8), (25.4, 1.8), (24.3, 10.3), (15.4, 10.2)]), 8.8, 12),
         part(r([(15.4, 1.8), (25.4, 1.8), (24.3, 10.3), (15.4, 10.2)]), 12, 13.7, 1.7, 'hipped'),
         # low range and canopy
         part(b(9.6, 14.9, 1.8, 13.4), 0, 4),
         part(b(8.2, 9.6, 1.8, 14.2), 3.3, 3.7),
         part(b(9.6, 14.9, 13.4, 14.2), 3.3, 3.7)]
    mark = ['.......###.',
            '......#####',
            '......#####',
            '......#.#.#',
            '#####.#####',
            '#######.#.#',
            '#.#.#######',
            '#####.#.#.#',
            '#.#.#######',
            '#####.#.#.#']
    o = r([(-14.2, -8.5), (C, -7.8), (C, 1.8), (26, 1.8), (24.8, 11), (14.9, 10.9), (14.9, 13.4), (9.6, 13.4), (9.6, 1.8), (X, 1.8), (X, 2.4),
           (-18.3, 2.5), (-18.3, -5.4), (-14.2, -5.4)])
    # From the garden: the long wing on the left, the pavilion on the right.
    return {'o': [o], 'p': p, 'v': 345, 'g': mark}
