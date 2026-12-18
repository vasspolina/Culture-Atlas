"""Festival d'Avignon: its seat, the Cloitre Saint-Louis, 20 rue du Portail Boquier, Avignon (the former Jesuit
novitiate, from the 1620s; wings harmonised and the south wing built by Jean Peru, 1685; rehabilitated by Jean Nouvel,
1987, for the festival's offices, a hotel and the ISTS theatre school).

The festival is held in some forty places, but its offices are here (the record's address), and the pin sits on the
building OpenStreetMap names 'Cloitre Saint-Louis'. OpenStreetMap cuts the complex into overlapping cadastral pieces
(hotel, monastery, chapel, ISTS), two to three levels, no heights. Drawn instead from satellite imagery (Esri World
Imagery, zoom 19) and photographs on Wikimedia Commons (Noviciat des jesuites (Avignon), Chapelle Saint-Louis): the
plane-tree court with three-storey ranges on the north, west and south, an arcaded gallery on the ground floor behind
their facades; a lower two-storey range on the east along rue du Portail Boquier, with the entrance door; in the
north-east corner a two-storey pavilion with the chapel behind it, under a small lantern. Plan positions are taken from
the mapped corners (the court about 38 by 38 m, the whole about 63 by 63 m). No height is published: the 15 m eaves and
18 m ridges of the three-storey ranges, the 11 m of the east range and the chapel and lantern heights are estimates
from the photographs (tall arcaded ground floor, two upper floors, low Provencal tile roofs).
`along` runs east (bearing 88.5, with the south front); `out` runs south. The entrance range is at along 0 to 11.3.
"""


def draw(h):
    s = h.site(88.5)
    part = h.part
    p = []

    def rng(a0, a1, o0, o1, eave, top, shape='hipped', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, top - eave, shape))

    # The three-storey ranges round the court: west (full length), north and south.
    rng(-51.5, -39.0, -46.5, 16.6, 15.0, 18.0)
    rng(-39.5, -7.2, -46.2, -34.0, 15.0, 18.0, 'gabled')
    rng(-39.5, 11.3, 3.6, 16.6, 15.0, 18.0)
    # The east range on rue du Portail Boquier, two storeys, the entrance passage through its middle.
    rng(-1.6, 11.3, -28.6, 4.0, 11.0, 13.5)
    # The pavilion in the north-east corner of the court, in front of the chapel; and the block in the south-east corner.
    rng(-11.0, -1.6, -33.8, -25.3, 11.0, 13.5)
    rng(-11.0, -1.6, -4.3, 3.8, 10.0, 12.5)
    # The chapel behind the pavilion, with its lantern.
    rng(-7.2, 11.6, -45.6, -28.6, 13.0, 16.5)
    rng(-5.0, -2.0, -40.0, -37.0, 19.5, 21.5, 'dome', base=14.0)
    # The block north of the north-west corner.
    rng(-42.8, -29.5, -55.1, -46.2, 11.5, 14.0)

    outline = s.ring([(-51.5, -46.5), (-42.8, -46.5), (-42.8, -55.1), (-29.5, -55.1), (-29.5, -46.2), (-7.2, -46.2),
                      (11.6, -45.6), (11.5, -28.6), (11.3, 16.6), (-51.5, 16.6)])
    # Its mark: a range on the court, two floors of windows over the arcaded gallery.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # From rue du Portail Boquier, looking west over the entrance range into the court.
    return {'o': [outline], 'p': p, 'v': 268, 'g': mark}
