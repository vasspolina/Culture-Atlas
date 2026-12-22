"""Armenian Center for Contemporary Experimental Art (NPAK / ACCEA), Pavstos Buzand 1/3, Yerevan.

The record is an organisation (founded 1992), but it has a building of its own: the government gave NPAK the
building at Pavstos Buzand 1/3 free of charge in 2002 (accea.info, about us). It is a Soviet-era tuff-clad block,
built in continuity with the Yerevanproject institute buildings next to it (now the municipality's second building).

Sources: accea.info (total internal floor area 1,823 m2; Grand Hall 552 m2 and 12 m high); a photograph on
accea.info showing a tall, almost windowless tuff block with the NPAK sign on an entrance canopy and Kochar's
"Melancholy" in front, the arched Yerevanproject building across the passage; Stefano Corbo Studio's 2019 renovation
study on divisare.com (sections and plans: a tall main block with a two-storey wing at its side); Esri aerial view
(long block with a pale ridge strip, a lower piece to its north-west); OpenStreetMap: the main block is way 31667078
(tagged 1/3, 5 levels, as a cadastre office), the low piece way 1062617366 (the NPAK node and its entrances).
Heights are estimates: main block walls 15 m, hipped roof to 18 m (12 m hall plus offices, 5 levels in OSM; the
Corbo section reads about 18 m); wing 8 m (the section reads about 7.6 m). Plan: the OSM outlines, kept as mapped.

`along` runs north-east along the main block's long south-east side from its south corner; `out` runs to the
north-west, square to it.
"""

MAIN = [[44.5178044, 40.1755792], [44.517605, 40.1754189], [44.517575, 40.1753948], [44.5174841, 40.1753236],
        [44.5174185, 40.175269], [44.5176069, 40.1751322], [44.51788, 40.1753517], [44.5179928, 40.1754423],
        [44.5178044, 40.1755792]]
WING = [[44.517233, 40.1755079], [44.5173881, 40.1753975], [44.5174841, 40.1753236], [44.517575, 40.1753948],
        [44.5175206, 40.1754351], [44.5174825, 40.1754633], [44.5173198, 40.1755791], [44.517233, 40.1755079]]


def draw(h):
    s = h.site(44, 40.1751322, 44.5176069)          # south corner of the main block
    a1, o1 = s.of([44.5179928, 40.1754423])         # east corner
    a2, o2 = s.of([44.5174185, 40.175269])          # west corner
    L, W = a1, -o2                                  # about 47 by 22 m
    p = []
    p.append(h.part(MAIN, 0, 15.0))                                        # the tuff block, mapped outline
    p.append(h.part(s.box(0.6, L - 0.6, -0.6, -W + 0.6), 15.0, 18.0, 3.0, 'hipped'))
    p.append(h.part(WING, 0, 8.0))                                         # two-storey wing with the entrances
    # entrance canopy on the passage front of the wing, towards the sculpture
    c = h.site(44, 40.1753948, 44.517575)
    p.append(h.part(c.box(-1.0, 3.5, -7.0, 0.0), 3.0, 4.2))
    return {
        'o': [MAIN, WING],
        'p': p,
        'v': 225,
        'g': [
            '...........',
            '...#####...',
            '..#######..',
            '..#######..',
            '..#######..',
            '..#######..',
            '..#######..',
            '###########',
            '#.#######..',
            '#.#######..',
            '###########',
        ],
    }
