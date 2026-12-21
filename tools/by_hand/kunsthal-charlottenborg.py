"""Kunsthal Charlottenborg, Copenhagen: the exhibition building (Udstillingsbygningen) of 1880 to 1883 by Albert Jensen
and Ferdinand Meldahl, at Nyhavn 2, east of Charlottenborg Palace's garden. The record stands for the Kunsthal, so it
draws this building only; the palace itself (1672 to 1683, the Royal Danish Academy of Fine Arts, on Kongens Nytorv) is
a separate building about 10 m to the west and is not drawn here. No other hand-drawn building covers it.

OpenStreetMap maps the exhibition building as an untagged outer way (44436967) of the Charlottenborg multipolygon
(relation 22836), with no heights, and puts the Kunsthal's arts-centre node (12.5883993, 55.6798701) inside it. The
outline matches the photographs and is kept (copied here as [lon, lat]): the range on Nyhavn, the wide block of halls
on Heibergsgade, the cross wing to the south of the open court, and the annex at the south end.
Sources: Danish Wikipedia "Charlottenborg" (completed 1883, architects, 1,200 m2 of exhibition space); photographs on
Wikimedia Commons: "Nyhavn southern side 02" (the long brick front on Nyhavn, two tall storeys, arched upper windows,
a flat roof behind the cornice) and "Kunsthal Charlottenborg" (the court side with the KUNSTUDSTILLING door, two wings
at a right angle, a railed flat roof with a low raised housing behind the parapet).
No heights are published. All heights are estimates scaled from the photographs against doors and windows: the main
ranges to the cornice 14 m, a low top-light housing over the halls to 15.5 m, the south annex 12 m.
`along` runs east-south-east with Nyhavn, from the court's west corner on Nyhavn; `out` runs south-south-west, away
from the canal. The Nyhavn front stands at out = 0.
"""

OUTLINE = [
    (12.5881402, 55.6801884), (12.5887453, 55.6800274), (12.5886740, 55.6799381), (12.5886476, 55.6799439),
    (12.5883254, 55.6795542), (12.5883468, 55.6795496), (12.5882757, 55.6794659), (12.5882682, 55.6794571),
    (12.5881659, 55.6794831), (12.5881252, 55.6794333), (12.5879862, 55.6794715), (12.5879504, 55.6794814),
    (12.5879900, 55.6795296), (12.5878864, 55.6795571), (12.5879616, 55.6796539), (12.5879192, 55.6796651),
    (12.5879710, 55.6797316), (12.5877939, 55.6797777), (12.5878009, 55.6797864), (12.5878721, 55.6798717),
    (12.5881252, 55.6798058), (12.5882177, 55.6799186), (12.5883112, 55.6800327), (12.5880632, 55.6801003),
]


def draw(h):
    s = h.site(115.5, 55.6801884, 12.5881402)
    o = [[list(p) for p in OUTLINE] + [list(OUTLINE[0])]]
    P = h.part
    parts = [
        P(s.box(0, 42.1, 0, 11), 0, 14),            # the range on Nyhavn
        P(s.box(17.3, 41.0, 11, 50.6), 0, 14),      # the halls on Heibergsgade
        P(s.box(0, 17.3, 38.9, 50.6), 0, 14),       # the cross wing south of the court
        P(s.box(12.4, 41.0, 50.6, 58.6), 0, 14),    # the halls' south end
        P(s.ring([(15.5, 58.6), (42.3, 58.6), (42.3, 70.1), (35.3, 70.2), (35.3, 76.3), (23.1, 76.2),
                  (23.1, 70.3), (15.9, 70.3)]), 0, 12),   # the south annex
        P(s.box(22, 36, 16, 54), 14, 15.5),         # top-light housing over the halls
        P(s.box(4, 38, 3.5, 7.5), 14, 15.2),        # housing over the Nyhavn range
    ]
    g = [
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 205, 'g': g}
