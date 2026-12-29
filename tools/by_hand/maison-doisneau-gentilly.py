"""Maison de la photographie Robert Doisneau, Gentilly: a small stone house of two storeys and an attic, alone beside the
town's library.

Sources: the mapped outline (OpenStreetMap way 81091490), which the IGN aerial confirms; heights measured in the national
laser survey (IGN LiDAR HD, surface less ground); photographs of the south front (photographiealecole.com, pariste.net,
paris-promeneurs.com, artdoc.photo).
Measured: 12.6 by 7 m, eaves about 6.8 m, ridge 10 m, dormers about 9 m. From the photographs: three dormers with hipped
tops over the three window bays, and gable walls that stand a little above the roof. Estimated: the gables' extra height
and the size of the dormers. The end chimneys and the later enclosure at the east end are left out.

`along` runs with the house, west to east (bearing 110); `out` runs from the street side to the door on the south.
"""


def draw(h):
    s = h.site(110, 48.8143, 2.347603)
    q = h.part(s.box(-6.4, 6.2, -3.7, 3.3), 0, 10.0, 3.2, 'gabled')
    p = [q]
    for a in (-6.4, 5.8):
        g = h.part(s.box(a, a + 0.4, -3.7, 3.3), 0, 10.4, 3.4, 'gabled')
        g[6] = 1
        p.append(g)
    for a in (-3.8, -0.2, 3.3):
        p.append(h.part(s.box(a - 0.8, a + 0.8, 0.6, 2.9), 6.9, 9.2, 0.7, 'hipped'))
    return {'o': [s.box(-6.4, 6.2, -3.7, 3.3)], 'p': p, 'v': 10, 'g': [
        '#.........#',
        '###########',
        '##.##.##.##',
        '###########',
        '#.........#',
        '#.#..#..#.#',
        '#.........#',
        '#.#..#..#.#',
        '#....#....#',
        '###########']}
