"""Kër Thiossane, Villa pour l'Art et le Multimédia, Villa 1695, Sicap Liberté II, Dakar: a family villa of the
SICAP housing estate (no architect or date published), where Momar François Sylla grew up, used since 2002 (opened
officially in September 2003) as a media-art centre, with the FabLab Defko Ak Niep since 2014.

Sources: OpenStreetMap, which names two buildings Kër Thiossane on the north side of Rue LIB-269: the villa (way
164511343, about 14 by 11 m, tagged arts centre with the FabLab's details and short name Kër Thiossane, two levels by
an import) and a strip about 3 by 21 m along its east side (way 249023926, one level, from a survey); an Esri World
Imagery aerial (z19) laid over those outlines, which shows light flat roofs over the villa with a pinkish section in the
middle, a tree over its back and a narrow dark strip on the east line; photographs on Wikimedia Commons
("Lettera27 - Ker Thiossane 4", "5" and "11", "Dak'Art 2014 39"), which show the villa from the street: a yellow
street wall about 2 m high carrying the centre's painted sign, bougainvillea behind it, then a single-storey yellow
front with a ledge or canopy across it, round vents high in the wall and a flat roof with a brown coping.

Published: nothing on size or height. Estimated: the villa's roof at 4.5 m (one tall storey; the photographs show no
upper floor, so OpenStreetMap's two levels are not drawn), the canopy at about 3 m and 1 m deep, the east strip at 3 m,
the street wall 2.2 m high on the north edge of the road as the aerial shows it. The outlines are OpenStreetMap's; the
canopy and the wall are placed from the aerial.

`s` is a frame at the pin, bearing 92 (the villa's street front): `along` runs east, `out` south towards the street.
The villa lies at along -16.5 to -2.2, out -5.5 to 5.7 (its front), the canopy at out 5.6 to 6.6; the street wall at out 6.8 to 7.0.
"""

VILLA = [[-17.4581543, 14.7135518], [-17.4581584, 14.7134546], [-17.4582887, 14.7134597],
         [-17.4582846, 14.7135569], [-17.4581543, 14.7135518]]
STRIP = [[-17.45815, 14.7134616], [-17.458148, 14.7135493], [-17.4581445, 14.7136304], [-17.4581163, 14.7136293],
         [-17.4581243, 14.7134425], [-17.4581508, 14.7134436], [-17.45815, 14.7134616]]


def draw(h):
    s = h.site(92)
    part = h.part
    p = [
        part(VILLA, 0, 4.5),                          # the villa: one tall storey, flat roof
        part(s.box(-16.4, -2.4, 5.6, 6.6), 2.8, 3.1),  # the canopy or ledge across its street front
        part(STRIP, 0, 3.0),                          # the one-level strip on the east line
        part(s.box(-17.0, 1.8, 6.8, 7.0), 0, 2.2),    # the yellow street wall with the sign
    ]
    return {
        'o': [VILLA, STRIP],
        'p': p,
        'v': 2,
        'g': [
            '...........',
            '###########',
            '.#########.',
            '.##.#.#.##.',
            '###########',
            '...........',
            '###########',
            '#..##.....#',
            '###########',
        ],
    }
