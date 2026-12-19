"""Museum der Moderne Salzburg, Moenchsberg 32: the house on the Moenchsberg (Friedrich Hoff Zwink, Munich; competition
1998, opened 23 October 2004), a flat-roofed box clad in Untersberg marble at the edge of the cliff above the old town.

The museum has two houses. The second, the Rupertinum in the old town (Wiener-Philharmoniker-Gasse 9), is about
500 m to the south-east and is not drawn: the record's pin (47.8009, 13.0383) lies inside the Moenchsberg building.

Sources. OpenStreetMap way 23193071 ("Museum der Moderne", 2 levels, flat roof) and its building part 412947885
(12 m), with a 2 m part in the south-east re-entrant and the M32 restaurant terrace (part 64055601, 2 m) on the
east. The outline is theirs, squared to north (it lies within a few decimetres of it) and agrees with Esri World
Imagery: one flat roof over a rectangle about 39 m east-west and 36 m north-south, with a full-height wing 12 m
wide running on south along the east side to 46 m, and a low walled forecourt beside it. Wikimedia Commons
photographs: the south front from the entrance plaza ("Museum der Moderne Moenchsberg", the 2010s), the east front
with the stairs to the restaurant ("... Frontansicht Foto Marc Haader"), and the house from Hohensalzburg and from
the Kapuzinerberg, which show it as a low white box with a dark glazed band along the north half of its ground floor
(the M32 restaurant, recessed under the marble). Published: 2,300 m2 on three exhibition levels, the cliff about
60 m above the town. No height is published. The 13 m to the roof is an estimate: in the plaza photograph the
south face of the east wing (12 m wide on the aerial) is as high as it is wide, and from Hohensalzburg the box is
about 0.4 of the 31 m Wasserturm beside it; OpenStreetMap gives 12 m. The forecourt wall (3.5 m), the restaurant
recess (4.5 m high, 3 m deep) and the terrace deck (1 m) are estimates from the photographs.

`along` runs north from the south-west corner of the main block's south line (lat 47.800645, lon 13.038041);
`out` runs east, towards the cliff edge and the old town.
"""


def draw(h):
    s = h.site(0, 47.800645, 13.038041)
    part = h.part
    p = [
        # the main block, back from the restaurant recess on the east
        part(s.box(9.6, 45.8, 0, 35.6), 0, 13),
        # the east wing, full height, running on south to the plaza
        part(s.box(0, 20, 26.6, 38.6), 0, 13),
        # the marble over the restaurant: the upper floors overhang the recessed glazing
        part(s.box(20, 45.8, 35.6, 38.6), 4.5, 13),
        # the low walled forecourt in the south-east re-entrant, with the ramp
        part(s.box(0, 9.6, 15.4, 26.6), 0, 3.5),
        # the M32 terrace on the cliff edge
        part(s.box(8.5, 45.8, 38.6, 52.8), 0, 1),
    ]
    o = [s.at(0, 15.4), s.at(0, 38.6), s.at(45.8, 38.6), s.at(45.8, 0), s.at(9.6, 0), s.at(9.6, 15.4)]
    mark = [
        '...........',
        '...........',
        '...........',
        '###########',
        '###########',
        '###########',
        '###########',
        '#####......',
        '#####......',
        '###########',
        '...........',
    ]
    return {'o': [o + [o[0]]], 'p': p, 'v': 295, 'g': mark}
