"""mayhaus (Ernst-May-Haus), Im Burgfeld 136, Siedlung Römerstadt, Frankfurt am Main.

The record is the ernst-may-gesellschaft, a society; the building it runs as its museum is the model house it leases at
Im Burgfeld 136: one house of a terrace, two storeys under a flat roof, by Ernst May's Neues Frankfurt office, 1927 to
1928 (restored by the society 2005 to 2009). OpenStreetMap maps it as way 102008879 (name Ernst-May-Haus, tourism=museum,
wikidata Q76633740), between the terraced houses 134 (east) and 138 (west), which are left to OpenStreetMap.

Sources: the OpenStreetMap outline (about 6.0 m wide and 9.85 m deep, taken as it is; Wikidata gives the same place,
50.15158, 8.63098) and one photograph, the garden (north) side on Wikimedia Commons ("Ernst-May-Haus Siedlung Roemerstadt
Rueckseite 15082010"): pink render, blue window frames, a raised ground floor with three steps to the garden door at
its east end. No street-side photograph was seen, so the south side is drawn plain. No height is published: 6.6 m to
the roof edge is measured off the photograph against the 6 m frontage; the 0.5 m steps are estimated.

Frame: `along` runs east (bearing 84) along the garden front from the house's north-west corner; `out` runs south,
from the garden front (out 0) to the street front on Im Burgfeld (out 9.85).
"""


def draw(h):
    s = h.site(84, 50.1516181, 8.6309259)          # north-west corner, garden side
    house = [[8.6310095, 50.1516238], [8.6309259, 50.1516181], [8.6309406, 50.1515296],
             [8.6310243, 50.1515353], [8.6310095, 50.1516238]]
    parts = [
        h.part(house, 0, 6.6, 0, 'flat'),
        h.part(s.box(4.6, 5.6, -0.9, 0), 0, 0.5, 0, 'flat'),     # steps to the garden door
        h.part(s.box(0.25, 5.75, 0.1, 9.75), 6.6, 6.75, 0, 'flat'),  # roof coping, set in from the party walls
    ]
    return {
        'o': [house],
        'p': parts,
        'v': 174,      # camera looks south at the garden front, the side the society shows
        'g': [
            '###########',
            '#.........#',
            '#.####.##.#',
            '#.####.##.#',
            '#.........#',
            '#.........#',
            '#.###..##.#',
            '#.###..##.#',
            '#.#.......#',
            '###########',
        ],
    }
