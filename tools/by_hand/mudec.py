"""Mudec, Museo delle Culture, Via Tortona 56, Milan (David Chipperfield Architects; competition 2000, opened 2015),
the new building inside the former Ansaldo works. Only the museum's own building is drawn, not the old Ansaldo sheds
around it (BASE Milano and the city's workshops to the south, the sawtooth halls to the east and west).

The museum has no street front: it stands in the middle of the block, a cluster of square blocks of different heights
clad in grey titanium zinc, set on a glazed ground floor, with the four-lobed central hall (the Agora) in the middle,
whose frosted-glass lantern rises above the roofs around it. Sources: David Chipperfield Architects' project page;
Dezeen (19 Nov 2014; photographs by Oskar Da Riz: the zinc blocks from the roofs, the lantern standing above the roof
gratings, a block cantilevered over the glazed ground floor); Wikimedia Commons ("Mudec (Museo delle Culture), Milan,
May 2018" 01 to 05, inside the Agora); Esri World Imagery for the roof plan and the shadows.

OpenStreetMap maps the building well in plan (relation 4792218, named Mudec, architect David Chipperfield): the outline
with a light well in the south block, the twelve blocks as parts, and the lantern, all at one height of 8 m. The plan
is kept as mapped (copied below); only the heights are drawn here. Published: two levels open to the
public, blocks of two, three and four storeys (Dezeen), 17,000 m2 of space. No height is published; all heights are
estimated from the photographs and the roof shadows: the glazed ground floor 6 m, the outer blocks 12 to 15 m, the
taller blocks beside the lantern 17 m, the south block over the entrance court 20 m, the lantern 24 m.

Positions are [lon, lat] as mapped. The outline runs at bearings 65 (along its north-west and south-east sides) and 155;
the entrance court opens to the south, towards Via Tortona, so the view looks north-north-west (v = 335). The pin stands
on the lantern.
"""
# as OpenStreetMap maps them, [lon, lat], copied here (the build overwrites assets/buildings/mudec.json)
OUTLINE = [[9.161252, 45.451595], [9.161493, 45.451673], [9.161454, 45.451735], [9.161862, 45.451868], [9.161514, 45.452401], [9.161361, 45.452351], [9.161327, 45.4524], [9.160814, 45.452236], [9.160879, 45.452132], [9.160808, 45.452107], [9.161034, 45.451758], [9.161127, 45.451788], [9.161252, 45.451595]]
WELL = [[9.161226, 45.45171], [9.16125, 45.45167], [9.161379, 45.451709], [9.161354, 45.451749], [9.161226, 45.45171]]
BLOCKS = [
    [[9.160879, 45.452132], [9.160893, 45.452108], [9.161165, 45.452194], [9.161085, 45.452323], [9.160814, 45.452236], [9.160879, 45.452132]],
    [[9.161402, 45.452236], [9.161184, 45.452168], [9.161116, 45.452272], [9.161332, 45.452341], [9.161402, 45.452236]],
    [[9.161361, 45.452351], [9.161327, 45.4524], [9.161085, 45.452323], [9.161116, 45.452272], [9.161361, 45.452351]],
    [[9.161509, 45.451987], [9.161662, 45.452031], [9.161563, 45.452185], [9.16141, 45.452138], [9.161509, 45.451987]],
    [[9.160879, 45.452132], [9.160808, 45.452107], [9.160914, 45.451939], [9.160986, 45.451961], [9.160879, 45.452132]],
    [[9.161127, 45.451788], [9.161034, 45.451758], [9.160914, 45.451939], [9.161099, 45.451997], [9.161181, 45.451869], [9.161093, 45.45184], [9.161127, 45.451788]],
    [[9.161454, 45.451735], [9.161338, 45.451916], [9.161093, 45.45184], [9.161252, 45.451595], [9.161493, 45.451673], [9.161454, 45.451735]],
    [[9.161375, 45.452144], [9.161385, 45.45208], [9.161408, 45.452049], [9.161452, 45.452016], [9.16146, 45.452002], [9.16146, 45.451974], [9.161447, 45.451957], [9.161427, 45.451944], [9.161381, 45.451938], [9.161364, 45.451939], [9.161311, 45.451956], [9.161277, 45.451956], [9.161235, 45.451943], [9.161219, 45.451941], [9.161189, 45.451949], [9.161166, 45.451971], [9.161179, 45.452032], [9.161177, 45.452046], [9.16115, 45.452083], [9.161152, 45.452106], [9.161168, 45.452117], [9.161187, 45.452122], [9.161238, 45.452124], [9.161265, 45.452137], [9.161289, 45.452158], [9.161301, 45.452163], [9.161327, 45.452166], [9.161346, 45.452164], [9.161371, 45.452153], [9.161375, 45.452144]],
    [[9.161534, 45.451994], [9.161569, 45.451942], [9.161775, 45.452006], [9.161642, 45.45221], [9.161563, 45.452185], [9.161662, 45.452031], [9.161534, 45.451994]],
    [[9.161514, 45.452401], [9.161642, 45.45221], [9.161456, 45.45215], [9.161332, 45.452341], [9.161514, 45.452401]],
    [[9.161454, 45.451735], [9.161361, 45.451875], [9.161775, 45.452006], [9.161862, 45.451868], [9.161454, 45.451735]],
    [[9.161099, 45.451997], [9.161142, 45.452011], [9.161043, 45.452157], [9.160893, 45.452108], [9.160986, 45.451961], [9.161099, 45.451997]],
]

# height of each mapped part, in the order OpenStreetMap gives them (part: where it stands, from the pin)
TOPS = [
    14,   # 0 north-west block
    16,   # 1 north block, with the H of roof lights
    11,   # 2 narrow band along the north side, in the north block's shadow
    17,   # 3 block east of the lantern
    12,   # 4 narrow band along the west side
    14,   # 5 south-west block
    20,   # 6 south block over the entrance court, with its light well
    24,   # 7 the lantern over the Agora
    12,   # 8 band along the east side, with the long roof light
    14,   # 9 north-east block
    15,   # 10 south-east block, roof lights
    17,   # 11 block west of the lantern
]


def draw(h):
    parts = [[[OUTLINE, WELL], 0, 6, 0, 'flat', None, 0]]        # the glazed ground floor under everything
    for i, ring in enumerate(BLOCKS):
        rings = [ring, WELL] if i == 6 else [ring]
        parts.append([rings, 0, TOPS[i], 0, 'flat', None, 0])
    return {
        'o': [OUTLINE, WELL],
        'p': parts,
        'v': 335,
        'g': [
            '...#####...',
            '..#.....#..',
            '..#.....#..',
            '###.....###',
            '#.#.....#.#',
            '#.#######.#',
            '#.........#',
            '###########',
        ],
    }
