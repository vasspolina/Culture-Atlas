"""National Museum of Egyptian Civilization, Fustat, Cairo (El-Ghamrawi; designed from 1980s, opened 2017, inaugurated 2021).

OpenStreetMap maps the museum as one multipolygon at 20 m with a 50 m tower part over the centre. The outline is
right against the satellite picture (Esri World Imagery) and is kept as the ground (its outer ring). The volumes are
drawn from that picture and from photographs of the entrance front seen from the plaza (Wikimedia Commons,
"National Museum of Egyptian Civilization 2022 01"): a near-square block of top-lit galleries, about 154 by 137 m,
built as a ring of wings round a courtyard and a central block, from which rises the square lantern tower with its
glass pyramid; to the south-south-east, joined by a short bridge, the lower entrance pavilion, turned 15 degrees
from the main block, opening on to the plaza.

Plan sizes come from the mapped outline. Heights: the tower's 50 m and the block's 20 m are OpenStreetMap's tags;
everything else is estimated from the photograph (the tower 50 m with a 13 m pyramid on a 23 m square, its shoulders
25 m, the central block 22 m, the ring 20 m, the entrance pavilion 14 m and 10 m, the bridge 8 m).

Main frame: `along` runs east by north (bearing 82) with the north and south fronts, `out` runs south by east, both
from the centre of the tower. Entrance frame: `along` runs bearing 67 with the pavilion's front, `out` to the
south-south-east, both from the pin, which stands on the pavilion's roof.
"""

OUTLINE = [
    [[31.2474051, 30.0088479], [31.2474772, 30.0088567], [31.2474461, 30.009047], [31.2472733, 30.0090282],
    [31.2472702, 30.0090496], [31.2474427, 30.0090683], [31.247438, 30.0090969], [31.2488296, 30.009267],
    [31.2488456, 30.0091694], [31.2490111, 30.0091897], [31.2490145, 30.0091686], [31.2490467, 30.0091725],
    [31.2490707, 30.0090252], [31.2490439, 30.009022], [31.2490475, 30.0090013], [31.2489751, 30.0089925],
    [31.2489997, 30.0088417], [31.2490719, 30.0088505], [31.249075, 30.0088314], [31.2491018, 30.0088347],
    [31.2491819, 30.0083437], [31.2491497, 30.0083397], [31.2491525, 30.0083227], [31.249048, 30.00831],
    [31.2490583, 30.0082624], [31.2489959, 30.0082547], [31.2490294, 30.0080504], [31.2488019, 30.0080224],
    [31.2488049, 30.0079816], [31.2487298, 30.0079725], [31.2487267, 30.0080133], [31.2483119, 30.0079626],
    [31.2483615, 30.0078641], [31.2483767, 30.0078339], [31.2484117, 30.0077646], [31.2485668, 30.0078222],
    [31.2485754, 30.0078049], [31.248598, 30.0078134], [31.2486436, 30.0077213], [31.2486603, 30.0076877],
    [31.2486656, 30.007677], [31.2486919, 30.0076868], [31.2487359, 30.0075979], [31.2487492, 30.0075711],
    [31.2487589, 30.0075515], [31.2487788, 30.0075589], [31.2487861, 30.0075441], [31.2487994, 30.0075173],
    [31.2488511, 30.0074128], [31.2488324, 30.0074058], [31.2488406, 30.0073893], [31.2486688, 30.0073255],
    [31.2486594, 30.0073445], [31.2486469, 30.0073399], [31.248633, 30.0073347], [31.2486072, 30.0073251],
    [31.2486016, 30.0073365], [31.2486279, 30.0073463], [31.2486413, 30.0073513], [31.2486325, 30.0073689],
    [31.2486201, 30.0073643], [31.2485866, 30.0073519], [31.2485601, 30.007342], [31.2485535, 30.0073553],
    [31.2485806, 30.0073653], [31.2486141, 30.0073778], [31.248626, 30.0073822], [31.248613, 30.0074084],
    [31.2485306, 30.0073778], [31.2484459, 30.0073463], [31.2484586, 30.0073207], [31.2484779, 30.0073279],
    [31.2485111, 30.0073402], [31.2485262, 30.0073458], [31.2485312, 30.0073358], [31.2485156, 30.00733],
    [31.2484826, 30.0073177], [31.2484636, 30.0073106], [31.2484742, 30.0072892], [31.2484924, 30.007296],
    [31.2485095, 30.0073023], [31.2485147, 30.0072917], [31.2484973, 30.0072852], [31.2484795, 30.0072786],
    [31.2485126, 30.0072116], [31.248493, 30.0072043], [31.2485003, 30.0071895], [31.2482634, 30.0071015],
    [31.2482561, 30.0071163], [31.2482366, 30.007109], [31.248203, 30.0071768], [31.2481483, 30.0071563],
    [31.2481007, 30.0072516], [31.2481557, 30.0072722], [31.2481346, 30.0073148], [31.2481533, 30.0073217],
    [31.2481447, 30.007339], [31.2482148, 30.007365], [31.248183, 30.0074291], [31.2481764, 30.0074425],
    [31.2481544, 30.0074869], [31.2481746, 30.0074944], [31.248107, 30.0076308], [31.2481331, 30.0076405],
    [31.2481245, 30.0076579], [31.2481762, 30.0076771], [31.2481838, 30.0076799], [31.2482517, 30.0077052],
    [31.2482957, 30.0077215], [31.2482674, 30.0077809], [31.2482498, 30.0078178], [31.2481881, 30.0079474],
    [31.2476377, 30.0078801], [31.2474814, 30.0088386], [31.247408, 30.0088297], [31.2474116, 30.0088074],
    [31.2473479, 30.0087996], [31.2473372, 30.008865], [31.2474011, 30.0088728], [31.2474051, 30.0088479]]
]


def draw(h):
    part = h.part
    m = h.site(82, 30.0085616, 31.2481461)       # the main block, from the tower's centre
    e = h.site(67)                               # the entrance pavilion, from the pin
    p = []
    # The ring of gallery wings round the courtyard.
    for a0, a1, o0, o1 in ((-59, 95, -69, -46), (-59, 95, 45, 68), (-59, -36, -46, 45), (70, 95, -46, 45)):
        p.append(part(m.box(a0, a1, o0, o1), 0, 20.0))
    # The stepped bays on the east and north-east fronts, as the outline steps out.
    p.append(part(m.box(76, 92, -58, -46), 0, 18.0))
    p.append(part(m.box(-73, -59, -44, -37), 0, 8.0))
    # The central block in the courtyard, lit by its own wells.
    p.append(part(m.box(-32, 45, -40, 37), 0, 22.0))
    # The tower: shoulders, the square stone lantern and its glass pyramid.
    p.append(part(m.box(-17, 17, -17, 17), 22.0, 25.0))
    p.append(part(m.box(-11.5, 11.5, -11.5, 11.5), 25.0, 50.0, 13.0, 'pyramidal'))
    # The bridge from the main block to the entrance pavilion.
    p.append(part(e.box(-1, 11, -40, -14), 0, 8.0))
    # The entrance pavilion: the upper hall, the lower front wing towards the plaza, the stair bay.
    p.append(part(e.box(-22, 33, -14, 21), 0, 14.0))
    p.append(part(e.box(-33, 14, 19, 48), 0, 10.0))
    p.append(part(e.box(14, 35, 21, 40), 0, 6.0))
    # Its mark: the glass pyramid on its lantern, over the long low galleries.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '...#####...',
            '...#####...',
            '.#########.',
            '###########',
            '###########']
    # Seen from the plaza: the camera looks north-north-west past the entrance pavilion at the tower.
    return {'o': OUTLINE, 'p': p, 'v': 337, 'g': mark}
