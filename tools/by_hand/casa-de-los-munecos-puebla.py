"""Casa de los Muñecos, 2 Norte 2, Puebla, museum of the university (BUAP): a three-storey tiled house front with white
stucco, a rippling cornice crowned with urns, and tile figures between the windows.

From photographs of the front (homepages.bluffton.edu, from the north-west and head on) and Esri's aerial picture, on which the
roof, the courts and the urns are measured. OpenStreetMap's outline of the museum also takes in the corner building to the south, which is
plainly another building (white roofs, taller, a grey stone front in the photograph): it is left out here, and
where the two meet behind the front is a guess. No height is published: the storeys and the cornice (16.2 m) are scaled
from the door, good to about 1.5 m; the roofs behind are estimates.

`along` runs north-north-east with the front on 2 Norte, from the corner of the block; `out` runs into the block.
"""


def draw(h):
    s = h.site(28.3, 19.0437215, -98.1970684)
    p = []
    N, S, W = 47.2, 10.8, 5.2           # the front's two ends and one bay of its upper floors
    ROOF = 15.2

    def b(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The house round its courts.
    b(S, N, 0.7, 9.3, ROOF)
    b(S, 17.2, 9.3, 29, ROOF)
    b(17.2, 28.4, 9.3, 14.6, ROOF)
    b(17.2, 28.4, 25.4, 31.5, ROOF)
    b(28.4, 38, 9.3, 43.5, ROOF)
    b(38, N, 25.2, 31.5, ROOF)
    b(46.3, N, 9.3, 25.2, ROOF)
    b(26, 28.4, 14.6, 25.4, 10.6)
    b(38, N, 31.5, 43.5, 9.5)
    b(18, 28.4, 31.5, 43.5, 13.5)
    # The front wall, its slabs and the cornice.
    b(S, N, 0, 0.7, 16.2)
    b(S, N, -0.15, 0, 5.2)
    b(S, N, -0.3, 0, 5.7, 5.2)
    b(S, N, -0.95, 0, 10.8, 10.5)
    b(S, N, -0.95, -0.8, 11.8, 10.8)
    b(S, N, -0.55, 0, 15.0, 14.4)
    b(S, N, -0.8, 0, 16.2, 15.6)
    # Pilasters between the bays, the cornice breaking forward over each, and the urns.
    for k in range(8):
        a = min(max(N - k * W, S + 0.5), N - 0.5)
        b(a - 0.35, a + 0.35, -0.3, 0, 14.4, 5.7)
        b(a - 0.8, a + 0.8, -1.15, 0, 16.2, 14.4)
        b(a - 0.45, a + 0.45, -0.9, 0, 17.0, 16.2)
        p.append(h.part(s.circle(a, -0.45, 0.5, 10), 17.0, 18.1))
    # Windows: a balcony each on the first floor, doors to the long balcony above; the portal is in the fifth bay from the north.
    for k in range(7):
        a = N - (k + 0.5) * W
        b(a - 0.95, a + 0.95, -0.25, 0, 14.0, 10.8)
        if k == 4:
            continue
        b(a - 0.95, a + 0.95, -0.25, 0, 9.4, 5.7)
        b(a - 1.5, a + 1.5, -0.8, 0, 6.7, 5.7)
    a = N - 4.5 * W
    b(a - 2.1, a - 1.5, -0.4, 0, 5.2)
    b(a + 1.5, a + 2.1, -0.4, 0, 5.2)
    b(a - 2.3, a + 2.3, -0.4, 0, 6.8, 5.2)
    b(a - 1.5, a + 1.5, -0.45, 0, 10.0, 6.8)
    o = [s.ring([(S, 0), (N, 0), (N, 43.5), (18, 43.5), (18, 29), (S, 29)])]
    # Its mark: urns on the rippling cornice, a figure between two windows, the long balcony.
    mark = ['#....#....#',
            '###.###.###',
            '###########',
            '#..#.#.#..#',
            '#..#####..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the north-west, across 2 Norte.
    return {'o': o, 'p': p, 'v': 138, 'g': mark}
