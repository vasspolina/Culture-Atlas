"""National Museum of Pakistan, Burns Garden, Karachi (plan outlined by F. A. Khan, 1959; the museum moved in, 1970).

OpenStreetMap maps the museum only as a point (node 5128917944, the record's pin) and the tall east block as an unnamed
building (way 737425538, about 21 by 60 m); the courtyard building behind it is not mapped. Positions come from that way
and from Esri and Bing aerial tiles: a two-storey range round an inner court, about 68 by 49 m, a lower inner ring with
two open garden courts and a ribbed-roof hall, and on the east the tall front block. Massing from the Commons front views
("National Museum of Pakistan, Karachi.jpg", "National Museum Front, Karachi, Pakistan.jpg", "National Museum of
Pakistan, Karachi 1.jpg"): a low front faced with a band of jali screens under the entrance canopy, above it a block with
deep vertical fins, and on its roof a folded-plate canopy. The two garden paths of the front views lead east from the
middle of that block, so the entrance front faces east. Published: the date and architect only. Estimated from the
photographs and aerials: the range and low front to 12 m, the finned block to 24 m, the canopy to 27.5 m, the inner ring
7 m. Both aerials show roofs leaning north; the tall block is drawn 2.5 m south of the traced roof. `along` runs east
(bearing 86) from the south-west corner of the range; `out` runs south, so the building lies at negative `out`.
"""


def draw(h):
    s = h.site(86, 24.852477, 67.017497)
    part = h.part
    p = []
    N, S = -47.5, 1.5            # north and south faces of the courtyard range
    E0, E1 = 68.8, 90.2          # west and east faces of the tall front block
    TN, TS = -57.0, 2.5          # its north and south ends
    # The two-storey range round the court.
    p.append(part(s.box(1, E0, N, -39.5), 0, 12))
    p.append(part(s.box(1, E0, -4, S), 0, 12))
    p.append(part(s.box(1, 17.5, -39.5, -4), 0, 12))
    p.append(part(s.box(61, E0, -39.5, -4), 0, 12))
    # The low terrace along the west side.
    p.append(part(s.box(-4.5, 1, -43, -1), 0, 4))
    # The lower inner ring round the two open courts (west court 31-39.5, east court 43-57), and the ribbed-roof hall.
    p.append(part(s.box(17.5, 31, -39.5, -4), 0, 7))
    p.append(part(s.box(31, 61, -39.5, -33), 0, 7))
    p.append(part(s.box(31, 61, -10.5, -4), 0, 7))
    p.append(part(s.box(39.5, 43, -33, -10.5), 0, 7))
    p.append(part(s.box(43, 57, -16.5, -10.5), 0, 7))
    p.append(part(s.box(57, 61, -33, -10.5), 0, 7))
    p.append(part(s.box(19.5, 30, -37, -9.5), 7, 10, 2, 'gabled'))
    # The front block: the low front with its jali band, the finned block set back above it, the folded-plate canopy.
    p.append(part(s.box(E0, E1, TN, TS), 0, 12))
    p.append(part(s.box(E1, E1 + 2.5, -48, -6.5), 0, 4.5))
    p.append(part(s.box(E0, E1 - 2.5, TN, TS), 12, 24))
    c0, c1, n = -48.7, -5.8, 8
    w = (c1 - c0) / n
    for i in range(n):
        p.append(part(s.box(E0 + 4, E1 - 6, c0 + i * w, c0 + (i + 1) * w), 24, 27.5, 1.5, 'gabled'))
    # The ground it covers.
    o = s.ring([(-4.5, -1), (1, -1), (1, S), (E0, S), (E0, TS), (E1, TS), (E1, -6.5), (E1 + 2.5, -6.5), (E1 + 2.5, -48),
                (E1, -48), (E1, TN), (E0, TN), (E0, N), (1, N), (1, -43), (-4.5, -43)])
    # Its mark: the zigzag canopy on the finned block, over the wide low front with its jali screens.
    mark = ['...#.#.#...',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    return {'o': [o], 'p': p, 'v': 266, 'g': mark}
