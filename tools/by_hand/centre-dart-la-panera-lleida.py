"""Centre d'Art la Panera, Plaça de la Panera 2, Lleida: the old grain exchange (12th to 13th century, an open loggia
on 21 stone columns 5.70 m tall; walled in after the cathedral chapter bought it in 1606; a cavalry barracks from 1860;
converted into the art centre, opened 2003).

From outside it reads as one plain brick hall under a tiled gable roof, two storeys, its blind gable to Plaça de la
Panera (north-east) and two rows of round-arched windows along the north-west side, over the Pati de la Panera. A long
skylight runs along the ridge under a flat overhanging lid, and a concrete stair and terrace block of two storeys
stands against the north-west side at its south-west end. The medieval columns are inside and do not show.

Sources: OpenStreetMap way 710535489 "Centre d'Art la Panera" (a clean rectangle, 37 by 23.5 m, which matches the
Esri World Imagery aerial) and way 1084223893 (the stair block, 9.8 by 10.5 m); the Catalan Wikipedia article (the
columns' height, two floors); Wikimedia Commons "LaPanera Lleida Nov2009.jpg" (from Plaça de la Panera: the gable,
the north-west side, the ridge skylight and the stair block) and "IPA-14276.JPG" (from the stair block's terrace:
the arched windows and the tiled eave). Published: the plan from the mapped outline. Estimated: the eave at 9.5 m and
the ridge at 16 m, scaled in the 2009 photograph from the gable's width and its door; the skylight's lid 6.4 by 28.5 m
from the aerial, about 1.5 m above the ridge; the stair block's floors and roof at 4.4 and 8.6 m.

Frame: h.site(39.5) at the hall's west corner: `along` runs north-east along the north-west side (0 to 37 m, the
Plaça de la Panera gable at 37), `out` runs south-east across the hall (0 to 23.5 m); the stair block is at out < 0.
"""

LAT, LON = 41.6171129, 0.6220892
L, D = 37.0, 23.5            # the hall: along, across
EAVE, RIDGE = 9.5, 16.0


def draw(h):
    s = h.site(39.5, LAT, LON)
    part = h.part
    mid = D / 2
    p = []
    # The hall: one brick block under a gable whose ridge runs its length.
    p.append(part(s.box(0, L, 0, D), 0, RIDGE, RIDGE - EAVE, 'gabled'))
    # The ridge skylight: a glazed band rising out of the roof, and the flat lid that overhangs it.
    p.append(part(s.box(6.0, 34.0, mid - 2.2, mid + 2.2), 13.5, 17.1))
    p.append(part(s.box(5.5, 34.0, mid - 3.2, mid + 3.2), 17.1, 17.5))
    # The stair and terrace block against the north-west side: an enclosed ground floor, an upper room against the
    # hall's wall, an open terrace on posts under a thin roof slab.
    p.append(part(s.box(0, 9.8, -10.5, 0), 0, 4.4))
    p.append(part(s.box(0, 9.8, -4.0, 0), 4.4, 8.1))
    for a in (0.0, 9.3):
        p.append(part(s.box(a, a + 0.5, -10.5, -10.0), 4.4, 8.1))
    p.append(part(s.box(0, 9.8, -10.5, 0), 8.1, 8.6))
    outline = [s.box(0, L, 0, D), s.box(0, 9.8, -10.5, 0)]
    # Its mark: the blind gable to the square, with its small door, and the skylight's lid on the ridge.
    mark = ['...#####...',
            '....###....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '###########',
            '###########',
            '###.#######',
            '###.#######']
    # Seen from Plaça de la Panera, as in the 2009 photograph: the gable and the north-west side with the stair block.
    return {'o': outline, 'p': p, 'v': 200, 'g': mark}
