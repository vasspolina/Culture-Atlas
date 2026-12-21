"""PICA, Perth Institute of Contemporary Arts: the former Perth Boys' and Girls' School, 51 James Street, in the Perth
Cultural Centre. Built 1895-96 by William Atkins for the Public Works Department (contract of 22 May 1895, opened
18 January 1897), additions of 1900; Federation Free Classical in red brick under hipped iron roofs, with a brick
clock tower and an open arcaded belvedere on the cultural-centre front. Converted for PICA by Donaldson and Warn,
opened 1991 (Wikipedia, 'Perth Institute of Contemporary Arts'). The record is the organisation; it occupies the whole
building, so the building is drawn.

Sources: OpenStreetMap's outline (way 147657144, 'Perth Institute of Contemporary Arts', wikidata Q2072568), which fits
the Esri aerial view once that view's shift of a few metres is allowed for; the aerial view's roofs: a large hipped
roof over the north-east range, a hipped west wing whose ridge runs across it, a lower hipped south range and a hipped
east end. Photographs on Wikimedia Commons: the north-east front from the cultural centre (March 2018), two storeys
of red brick, the tower near its west end with a three-arched entrance porch at its foot, a clock, a white oriel bay
and an arcaded belvedere under a hipped cap; and the south side seen from Central Park (January 2021). Published:
dates, builder, style. Estimated from the photographs: every height (walls 10.5 m to the eaves, the north range's
roof 4.5 m, the south range's 3.5 m, the tower's brick 16.8 m, the belvedere to 20 m, its cap to 22.3 m, the porch
4.5 m), the line between the north and south ranges, and the belvedere's width. Plan sizes are OpenStreetMap's
(about 57 by 35 m overall, the tower bay 10 m wide, projecting 4.5 m).

The pin lies inside the building.

`along` runs east-south-east (bearing 118.3) along the north-east front, from the west wing's outer corner
(along = 0) to the east end (along = 57); `out` runs south-south-west, square to it, from the tower's front
(out = -24.2) through the main front (out = -19.7) to the south wall (out = 10.7).
"""

LAT, LON = -31.9497332, 115.8599296     # the west wing's outer corner (OpenStreetMap node)

# OpenStreetMap's outline of PICA (way 147657144), [lon, lat].
OUTLINE = [[115.8603381, -31.9500290], [115.8600158, -31.9498814], [115.8600333, -31.9498538],
           [115.8599337, -31.9498082], [115.8599696, -31.9497516], [115.8599296, -31.9497332],
           [115.8599804, -31.9496534], [115.8600238, -31.9496733], [115.8600354, -31.9496551],
           [115.8600581, -31.9496194], [115.8601617, -31.9496668], [115.8601985, -31.9496090],
           [115.8602452, -31.9496305], [115.8602904, -31.9496511], [115.8602677, -31.9496869],
           [115.8605468, -31.9498146], [115.8605329, -31.9498365], [115.8604835, -31.9499154],
           [115.8604706, -31.9499096], [115.8604226, -31.9498876], [115.8604026, -31.9499177],
           [115.8604287, -31.9499297], [115.8604124, -31.9499553], [115.8604493, -31.9499722],
           [115.8604602, -31.9499772], [115.8604379, -31.9500123], [115.8604252, -31.9500323],
           [115.8603561, -31.9500006], [115.8603381, -31.9500290]]

EAVES = 10.5


def draw(h):
    s = h.site(118.3, LAT, LON)
    part = h.part
    p = []

    # North-east range along the cultural centre, the main hipped roof.
    p.append(part(s.box(4.7, 55.6, -19.7, -6), 0, EAVES + 4.5, 4.5, 'hipped'))
    # South range behind it, a lower hipped roof.
    p.append(part(s.box(15.8, 49.6, -6, 10.7), 0, EAVES + 3.5, 3.5, 'hipped'))
    # West wing, its ridge running across the building, and the low stair block on its outer side.
    p.append(part(s.box(4.5, 15.8, -16.9, 7.2), 0, EAVES + 4.5, 4.5, 'hipped'))
    p.append(part(s.box(0, 4.6, -10.1, 0), 0, EAVES))
    # East end, hipped.
    p.append(part(s.box(49.1, 57, -6.9, 7.1), 0, EAVES + 4, 4, 'hipped'))
    p.append(part(s.box(49.6, 55.6, 7.1, 10.7), 0, EAVES))
    p.append(part(s.box(55.6, 57, -16.9, -6.9), 0, EAVES))

    # The tower: brick shaft over the entrance porch, an open arcaded belvedere, a hipped cap.
    p.append(part(s.box(15.8, 25.7, -24.2, -16.9), 0, 16.8))
    p.append(part(s.box(16.8, 24.7, -23.6, -17.5), 16.8, 20.0))
    p.append(part(s.box(16.3, 25.2, -24.1, -17.0), 20.0, 22.3, 2.3, 'hipped'))

    return {
        'o': [OUTLINE],
        'p': p,
        'v': 208,
        'g': [
            '.......#...',
            '......###..',
            '......#.#..',
            '......###..',
            '......###..',
            '.#########.',
            '###########',
            '#.#.#.###.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
