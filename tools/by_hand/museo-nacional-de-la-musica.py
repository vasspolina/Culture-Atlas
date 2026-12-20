"""Museo Nacional de la Música, Calle Capdevila (Cárcel) No. 1 between Habana and Aguiar, La Habana Vieja: the house of
the merchant Francisco Miguel Pons y Seguí, by the architect Francisco Ramírez y Ovando, 1905 to 1907, on the lots of
three older houses (Aguiar 2 and 4, Habana 1); seat of the Secretaría de Estado from 1936, the music museum's home since
1971, opened to the public after a restoration in 1981; closed again for restoration since 2007, the collection shown
meanwhile at Obrapía 509. The house drawn is the Capdevila one, where the record's pin stands.

An eclectic front after the Italian Renaissance, in stone, of two tall storeys on the whole block face along Capdevila,
looking north-north-west across the avenue to the park on the site of the old Cárcel: a ground-floor arcade (portal) of
seven arches on columns over the pavement, a main floor with a recessed loggia of three arches, a heavy cornice and a
balustrade round the flat roof. On the roof, set back, the cupola over the central hall (white, with an oculus), and a
plainer upper storey of rooms behind it, with its own balustrade.

Sources: Spanish Wikipedia ("Museo Nacional de la Música de Cuba": owner, architect, dates, 653 m², flat roof
(azotea), ground floor, main floor and an upper floor of rooms, the cupola); EcuRed (stone front); OpenStreetMap (way
23945173, "Museo Nacional de la Música", addr Capdevila 1, Wikidata Q19368119); photographs seen: the Capdevila front
from the park (cubadecentel.com, 2019: seven arches, the loggia, the balustrade, the cupola, the upper storey behind it
over the east part and along the back), the corner of Capdevila and Aguiar (cubadecentel.com, 2018: the arcade, the
long Aguiar side), the corner of Capdevila and Habana (EcuRed: the arcade, the Habana side); Esri World Imagery (zoom
19: the tiled roof, the cupola, the higher east part casting its shadow north-west onto the lower roof).

The mapped way covers 1068 m², running 37 m back along Aguiar; the house is published at 653 m². The mapped notch on
Calle Habana marks the house's back wall, 21.8 m behind the front: cut there the outline covers about 660 m², so the
mapped front corners and the notch are kept and the part behind (another house on Aguiar, merged into the way) is left
out. No dimensions are published; estimated from the front photograph, scaled on the 27 m front: first-floor line
5.5 m, roof 11.8 m, balustrade top 13.0 m; the arcade 4 m deep, columns 0.7 m; the cupola about 5 m across, its top
near 16.7 m; the upper storey's roof 16.4 m, its balustrade 17.2 m. The cupola and the upper storey are placed from the
photograph and the aerial view, which leans (the roof shows a few metres east of the outline), so to about 2 to 3 m.

`along` runs east-north-east along the Capdevila front, from the corner of Calle Habana (along = 0) to the corner of
Aguiar (along = 27.1); `out` runs south-south-east, into the block, away from Capdevila (the front is out = 0). The
pin stands on the building, near the back of the roof.
"""

W = [-82.3556894, 23.1437519]     # corner of Capdevila and Habana
N = [-82.3554581, 23.1438705]     # corner of Capdevila and Aguiar
E = [-82.3552087, 23.14362]       # mapped back corner on Aguiar (the mapped block runs on over the next house)
N1 = [-82.3555271, 23.1436099]    # back wall, east end of the notch
N2 = [-82.3555984, 23.1435747]    # back end of the Habana side

FLOOR = 5.5        # first-floor line, over the arcade
ROOF = 11.8
PARAPET = 13.0
TOP3 = 16.4        # the set-back second floor (third level)
PARAPET3 = 17.2


def draw(h):
    import math
    k = math.cos(math.radians(W[1])) * 111320
    bearing = math.degrees(math.atan2((N[0] - W[0]) * k, (N[1] - W[1]) * 111320))
    s = h.site(bearing, W[1], W[0])
    part = h.part
    front = s.of(N)[0]                         # 27.1 m
    e_back = s.of(E)                           # (35.8, 36.8): the mapped corner
    n1, n2 = s.of(N1), s.of(N2)                # (6.8, 21.9), (-1.5, 21.8)
    back = (n1[1] + n2[1]) / 2                 # the back wall, 21.8 m behind the front

    def aguiar(o):                             # along of the Aguiar wall at a given out
        return front + (e_back[0] - front) * o / e_back[1]

    def habana(o):
        return n2[0] * o / n2[1]

    outline = s.ring([(0, 0), (front, 0), (aguiar(back), back), n1, n2])
    outline[0], outline[1], outline[3], outline[4], outline[5] = W, N, N1, N2, W
    depth = 4.0                                # the arcade
    p = []
    # Ground floor behind the arcade.
    ground = [(habana(depth), depth), (aguiar(depth), depth), (aguiar(back), back), n1, n2]
    p.append(part(s.ring(ground), 0, FLOOR))
    # The main floor over the whole house, the arcade included.
    p.append(part(outline, FLOOR, ROOF))
    # Solid corner piers of the arcade, then the columns between its seven arches.
    bay = front / 7
    p.append(part(s.box(habana(depth) + 0.1, 1.2, 0, depth), 0, FLOOR))
    p.append(part(s.box(front - 1.2, aguiar(depth) - 0.1, 0, depth), 0, FLOOR))
    for i in range(1, 7):
        p.append(part(s.circle(i * bay, 0.45, 0.35, 12), 0, FLOOR))
    # Balustrade round the roof on the three street sides.
    t = 0.35
    p.append(part(s.box(0, front, 0, t), ROOF, PARAPET))
    p.append(part(s.ring([(front - t, 0), (front, 0), (aguiar(back), back), (aguiar(back) - t, back)]), ROOF, PARAPET))
    p.append(part(s.ring([(0, 0), (t, 0), (n2[0] + t, n2[1]), (n2[0], n2[1])]), ROOF, PARAPET))
    # The cupola over the central hall: drum, dome, finial.
    da, do = 12.0, 12.0
    p.append(part(s.circle(da, do, 2.6, 24), ROOF, 13.4))
    p.append(part(s.circle(da, do, 2.4, 24), 13.4, 16.0, 2.6, 'dome'))
    p.append(part(s.circle(da, do, 0.45, 12), 15.8, 16.7, 0.3, 'dome'))
    # The set-back upper storey: a wing on the Aguiar side and a range along the back, each with a balustrade.
    wing = (16.5, aguiar(8.0) - 2.0, 8.0, back - 0.3)
    rear = (0.6, 16.5, 16.0, back - 0.3)
    for a0, a1, o0, o1 in (wing, rear):
        p.append(part(s.box(a0, a1, o0, o1), ROOF, TOP3))
        p.append(part(s.box(a0, a1, o0, o0 + 0.3), TOP3, PARAPET3))
    return {
        'o': [outline],
        'p': p,
        'v': round((bearing + 90) % 360),
        'g': [
            '.....#.....',
            '....###....',
            '#.#.###.#.#',
            '###########',
            '#.##...##.#',
            '#.##.#.##.#',
            '###########',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
