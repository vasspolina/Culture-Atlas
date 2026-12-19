"""Neue Galerie New York: the William Starr Miller House, 1048 Fifth Avenue (Carrere and Hastings, 1914; restored for
the museum by Annabelle Selldorf, opened 2001).

A Louis XIII townhouse on the southeast corner of Fifth Avenue and East 86th Street: brick and limestone over a
rusticated ground storey, a balustraded cornice and a steep slate mansard with pedimented dormers and round oculi,
chimneys standing on the party walls. Sources: the building's Wikipedia article (corner, architects, date, "six-story"
with basement and attic) and the Commons photograph "Neue Gallery (48059179353).jpg", taken from the corner to the
northwest, which shows the short Fifth Avenue front of three bays and the long 86th Street side of six. The footprint is
OpenStreetMap's (NYC building footprints, about 14 m on Fifth Avenue and 30 m on 86th Street), kept as it is; its
height, 23.1 m to the top of the mansard, is used for the roof. The storey heights (ground storey 6.5 m, cornice 16 m,
balustrade 17.6 m), the dormers' places and sizes and the chimneys (about 25.5 m) are estimated from the photograph.
`along` runs up Fifth Avenue (bearing 29) from the neighbour on the south to 86th Street; `out` runs east, away from the
avenue: the Fifth Avenue front is at out = -15.2, the 86th Street side at along = 7.1, the back wall at out = 15.1.
"""


def draw(h):
    s = h.site(29)
    part = h.part
    # OpenStreetMap's footprint, in metres: the corner's first 8 m on 86th Street stand 1.1 m back.
    foot = [(-7.2, -15.2), (6.0, -15.2), (6.0, -7.1), (7.1, -7.1), (7.1, 15.1), (-7.3, 15.1)]

    def grow(d):
        """The footprint moved d metres out on its street faces (negative: in); the party walls stay where they are."""
        a0, a1, o0 = -7.2, 7.1 + d, -15.2 - d
        return s.ring([(a0, o0), (6.0 + d, o0), (6.0 + d, -7.1 - d), (a1, -7.1 - d), (a1, 15.1),
                       (a0, 15.1)])

    p = []
    # The rusticated ground storey over the basement, then the two brick storeys up to the cornice.
    p.append(part(s.ring(foot), 0, 6.5))
    p.append(part(s.ring(foot), 6.5, 16.0))
    # The cornice, projecting a little, and the balustrade above it.
    p.append(part(grow(0.4), 16.0, 16.8))
    p.append(part(grow(-0.1), 16.8, 17.6))
    # The mansard, set back behind the balustrade, to OpenStreetMap's 23.1 m.
    p.append(part(grow(-0.7), 16.8, 23.1, 6.3, 'mansard'))
    # The tall pedimented dormers: one in the middle of the Fifth Avenue front, three on 86th Street.
    for a in (-0.6,):
        p.append(part(s.box(a - 0.9, a + 0.9, -15.0, -12.8), 17.6, 21.6, 1.0, 'gabled'))
    for o in (-10.6, -1.6, 8.8):
        p.append(part(s.box(4.9, 6.9, o - 0.9, o + 0.9), 17.6, 21.6, 1.0, 'gabled'))
    # Chimneys on the south party wall and at the back.
    for a0, a1, o0, o1 in ((-7.2, -5.9, -12.5, -10.0), (-7.2, -5.9, -0.8, 1.7), (2.0, 4.5, 13.8, 15.1)):
        p.append(part(s.box(a0, a1, o0, o1), 20.0, 25.5))
    # Its mark on the map: the Fifth Avenue front, chimneys, the mansard and its dormer, three storeys of windows.
    mark = ['..#.....#..',
            '..#######..',
            '.####.####.',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the corner of Fifth Avenue and 86th Street, as in the photograph: the camera looks south-southeast.
    return {'o': [s.ring(foot)], 'p': p, 'v': 150, 'g': mark}
