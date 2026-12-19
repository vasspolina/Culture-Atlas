"""Site Gallery, 1 Brown Street, Sheffield, in the Cultural Industries Quarter: the council-owned Edwardian block between
Brown Street, the Grinders Hill steps and Shoreham Street, where the gallery has been since 1988. DRDH Architects'
extension (about GBP 1.7 million, reopened September 2018) took over the former film studios beside the 1916 red-brick
building and gave the gallery one 37 m street front in Danish red brick, ribbed for most of its length, flat where the
cafe and shop windows are, carried on steel brackets because the City Archives lie beneath; Tim Etchells's illuminated
words "everything is different today" stand on its parapet. The rest of the block (the glazed studio storey, the 1916
gabled front, the offices and the archives behind towards Shoreham Street) is the same mapped building and is drawn
with it.

Sources: OpenStreetMap way 104029576 (one building, no name or height; the "Site Gallery" node, wikidata Q7531757,
stands inside it on the Brown Street side), kept as the outline. Wallpaper* on the 2018 project (37 m ribbed facade,
main gallery 262 sq m with 5 m ceilings, a roof light across the width of the gallery at its far end, recording
studios behind and above the gallery); sitegallery.org (the old film studios beside the 1916 red-brick building).
Geograph photographs: 8102756 (July 2025, looking east-north-east along Brown Street: the ribbed front nearest, the
flat-brick bay with two upper windows and the sign above it, then a lower two-storey brick front with a glazed set-back
storey under an overhanging roof, the narrow 1916 front with its gable to the street, and a flat-topped three-storey
brick front at the Grinders Hill end), 6383785 and 8045616 (the flat-brick bay and the sign, straight on). Esri World
Imagery at zoom 19 for the roofs: a light roof over the gallery with an upstand across its south-west end and a long
upstand parallel to the street, a white roof slab over the studio storey, darker flat roofs over the rear half.

Published: the plan (from the mapped outline, which the imagery matches) and the 37 m facade length. Estimated, from
the door heights in the photographs and the 5 m gallery ceilings: gallery front 8.5 m (the street falls to the
south-west, so it reads taller there); the sign to 10.3 m; the brick front below the studio storey 7.5 m, the glazed
storey to 10.5 m with its roof slab to 11 m; the 1916 front 11 m to the eaves, 13.5 m to the gable; the end building
11 m; the rear roofs 8 and 9 m. The ground falls from Brown Street to Shoreham Street (the archives sit a storey below
the gallery); the model stands on one level, with heights as seen from Brown Street.

`along` runs north-east (bearing 51) with the Brown Street front, from the block's west corner at the passage to
Shoreham Street (53.376627, -1.466734); `out` runs square to it, to the south-east, into the block. The gallery front
runs from along 0 to 37.3, the 1916 front from 49 to 55, the block ends at the Grinders Hill steps at along 60.5.
"""

OUTLINE = [
    [-1.4667344, 53.3766274], [-1.4663054, 53.3768117], [-1.4662782, 53.3768234], [-1.466243, 53.3768386],
    [-1.4660915, 53.3769304], [-1.4660268, 53.3769696], [-1.4659304, 53.3769274], [-1.465624, 53.3767933],
    [-1.465692, 53.3767565], [-1.4657516, 53.376721], [-1.4658085, 53.3766824], [-1.4658716, 53.3766365],
    [-1.4659408, 53.3765816], [-1.4660097, 53.3765222], [-1.4660701, 53.3764624], [-1.4662577, 53.3762726],
    [-1.4662993, 53.3762846], [-1.4663253, 53.3763055], [-1.4663473, 53.3763231], [-1.466466, 53.3764159],
    [-1.4667344, 53.3766274]]


def draw(h):
    s = h.site(51.0, 53.3766274, -1.4667344)
    part = h.part
    p = []
    # The gallery: DRDH's red-brick front on Brown Street and the galleries behind it.
    p.append(part(s.ring([(0, 0), (35.1, 2.0), (37.3, 2.1), (37.3, 16), (-0.5, 16)]), 0, 8.5))
    # The roof light across the width of the gallery at its far (south-west) end, and the long upstand behind.
    p.append(part(s.box(4.5, 6.5, 2.5, 15), 8.5, 9.3))
    p.append(part(s.box(12, 30, 12.5, 14.5), 8.5, 9.3))
    # "everything is different today", the lettering on its frame above the flat-brick bay.
    p.append(part(s.box(21, 36, 1.6, 2.0), 8.5, 10.3))
    # The lower brick front with the glazed studio storey set back on it under an overhanging roof slab.
    p.append(part(s.ring([(37.3, 2.1), (40.2, 2.3), (49, 1.3), (49, 14), (37.3, 14)]), 0, 7.5))
    p.append(part(s.box(37.8, 48.5, 4, 13), 7.5, 10.5))
    p.append(part(s.box(37.3, 49, 2.5, 14), 10.5, 11.0))
    # The 1916 front, three storeys with its gable to the street.
    p.append(part(s.ring([(49, 1.3), (54.4, 0.7), (55, 0.6), (55, 14), (49, 14)]), 0, 13.5, 2.5, 'gabled'))
    # The flat-topped brick building at the Grinders Hill end.
    p.append(part(s.ring([(55, 0.6), (60.5, 0), (62.5, 7.6), (64.2, 14), (55, 14)]), 0, 11))
    # The rear half towards Shoreham Street (offices, studios, the City Archives below), flat roofs.
    p.append(part(s.ring([(-0.5, 16), (32, 16), (32, 38.8), (30.0, 39.4), (22.7, 42.0), (-0.3, 50.6), (-1.6, 47.8),
                          (-1.4, 44.9), (-1.3, 42.5), (-1.0, 29.5)]), 0, 8))
    p.append(part(s.ring([(32, 16), (37.3, 16), (37.3, 14), (64.2, 14), (68.9, 32.1), (62.8, 32.4), (57.3, 33.0),
                          (51.6, 33.9), (45.2, 35.3), (37.7, 37.1), (32, 38.8)]), 0, 9))
    return {
        'o': [OUTLINE],
        'p': p,
        # Looking east-south-east along Brown Street at the ribbed front, as in the Geograph photographs.
        'v': 115,
        'g': [
            '.##.#.###.#',
            '..#...#...#',
            '###########',
            '#..#..#####',
            '#..#..#....',
            '###########',
            '#.##..#####',
            '#.##..#....',
            '###########',
        ],
    }
