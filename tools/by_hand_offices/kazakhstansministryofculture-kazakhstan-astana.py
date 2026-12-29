"""House of Ministries, Mangilik El Avenue 8, Astana: its southern wing, where the Ministry of Culture and Information has
entrance 14 (gov.kz). The building is a white crescent about a kilometre long in two mirrored wings; the northern one, across
the axis of the avenue, is left out, and so are the two golden towers between them, which are other bodies' (the one a
courthouse, the other offices). Until 29 Dec 2026 the atlas drew the southern tower here, as a plain cylinder.

Mapped, block by block (OpenStreetMap relation 19990253, kept in mapped/house-of-ministries.json): every outline, the number
of storeys of each block, 15 falling to 10 along the crescent, the two-storey base, the seven-storey range along the court,
the bays on the court side and the archway, open to 27 m under four storeys. The archway's top, 39 m, is that of the
13-storey block beside it: three metres to a storey, used for every block. Photographs (Wikimedia Commons, "House of
Ministries (15118095121)", "Astana-2021-10 - 29"): the steps in the roof line, the stone base, the golden bays.
Simplified: a line stands for every second floor, and the archway's round head is drawn flat.
"""

STOREY = 3.0
BASE = 2 * STOREY


def draw(h):
    m = h.load('house-of-ministries.json')
    p = []
    for b in m['parts']:
        ring, n = b['ring'], b['levels']
        if b['height']:                     # the storeys over the archway
            lo, hi = float(b['min_height']), float(b['height'])
        elif b['min_level']:
            lo, hi = BASE, n * STOREY
        else:                               # the base: a plinth, and a coping that lines its edge
            p.append(h.part(ring, 0, BASE - 1.2))
            p.append(h.part(ring, BASE - 1.2, BASE))
            continue
        z = lo
        while hi - z > 2 * STOREY + 1.5:
            p.append(h.part(ring, z, z + 2 * STOREY))
            z += 2 * STOREY
        p.append(h.part(ring, z, hi - 1.0))
        p.append(h.part(ring, hi - 1.0, hi))
    mark = ['....#######',
            '..#########',
            '.###.#.#.##',
            '.##########',
            '##.#.#.#...',
            '#######....',
            '##.#.#.....',
            '######.....',
            '##.#.......',
            '#####......']
    return {'o': [m['outline']], 'p': p, 'v': 285, 'g': mark}
