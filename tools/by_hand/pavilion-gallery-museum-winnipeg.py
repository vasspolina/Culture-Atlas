"""The Pavilion, Assiniboine Park, 55 Pavilion Crescent, Winnipeg, by Cyril Chivers of Northwood and Chivers, 1929-30.

A mock-Tudor park pavilion: two long wings with steep half-hipped roofs, gable ends to the south and north, a lower
roof with three dormers between them, and behind it, on the centre line, a tall tower whose half-timbered top storey
overhangs the plain shaft under a steep half-hipped roof. A glass conservatory with a rounded end stands behind it.

Sources: OpenStreetMap way 236764833 (the outline; 34.8 m across the front), Esri World Imagery (roof ridges, the flat
deck, the conservatory) and five Flickr photographs, among them a drone view of the south front and two of the north
side. Heights were scaled from the front and back photographs against the mapped width: wing ridges 15 m, wing eaves
7.7 m, deck 12.3 m, tower about 32 m. They are estimates; no tower height was found. The pergolas and flagpole are left
out.

`along` runs along the south front from its west corner (bearing 88), `out` is negative going north, into the building.
"""
from math import cos, pi, sin


def draw(h):
    s = h.site(88.3, 49.87219 - 20.9 / 111320, -97.23017 - 22.2 / (111320 * 0.6445))
    part = h.part
    p = []

    def slope(ring, base, top, roof, down):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = down % 360
        return q

    # The two wings, ridges running north to south.
    p.append(part(s.box(0, 11.4, -23.3, 0), 0, 15, 7.3, 'half-hipped'))
    p.append(part(s.box(23.4, 34.8, -24.2, 0), 0, 15, 7.3, 'half-hipped'))
    # The middle: walls, the front and back slopes, and the flat deck between the wing ridges.
    p.append(part(s.box(11, 24, -23.0, -3.2), 0, 7.3))
    p.append(slope(s.box(8, 27, -10.0, -2.8), 7.3, 12.3, 5.0, 178.3))
    p.append(slope(s.box(8, 27, -23.2, -17.5), 7.3, 12.3, 5.0, 358.3))
    p.append(part(s.box(6.5, 29, -17.5, -10.0), 7.3, 12.3))
    # The entrance front with the name on it, under the upper terrace.
    p.append(part(s.box(11.4, 23.4, -3.2, -0.6), 0, 4.8))
    # Three dormers.
    for a in (12.6, 17.4, 22.2):
        p.append(part(s.box(a - 0.9, a + 0.9, -7.6, -4.4), 8.4, 10.9, 1.1, 'gabled'))
    # The chimneys on the inner slopes of the wings.
    p.append(part(s.box(6.2, 7.2, -14.5, -13.3), 12, 16.4))
    p.append(part(s.box(29.4, 30.4, -14.5, -13.3), 12, 16.4))
    # The tower: shaft, balconies, the overhanging half-timbered storey and its roof.
    c = 17.6
    p.append(part(s.box(c - 3.6, c + 3.6, -23.6, -16.2), 0, 22))
    p.append(part(s.box(c - 1.5, c + 1.5, -24.5, -15.3), 17.2, 18.5))
    p.append(part(s.box(c - 4.5, c + 4.5, -21.4, -18.4), 17.2, 18.5))
    p.append(part(s.box(c - 4.0, c + 4.0, -24.2, -15.6), 22, 26.2))
    p.append(part(s.box(c - 4.0, c + 4.0, -24.2, -15.6), 26.2, 32, 5.8, 'half-hipped'))
    # The conservatory and its rounded end.
    p.append(part(s.box(9.4, 25, -31.2, -23.2), 0, 5.2, 1.8, 'gabled'))
    end = [(c - 0.5 + 4.6 * cos(pi * i / 12), -31.2 - 4.6 * sin(pi * i / 12)) for i in range(13)]
    p.append(part(s.ring(end), 0, 4.4))
    outline = s.ring([(0, 0), (0, -23.3), (9.4, -23.3), (9.4, -31.2)] + [e for e in reversed(end)] +
                     [(25, -31.2), (25, -24.2), (34.8, -24.2), (34.8, 0), (23.4, 0), (23.4, -0.6), (11.4, -0.6), (11.4, 0)])
    return {
        'o': [outline],
        'p': p,
        'v': 358,
        'g': [
            '.....#.....',
            '....###....',
            '....###....',
            '....#.#....',
            '..#.###.#..',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }
