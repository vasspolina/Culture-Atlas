"""Mediamatic, Dijksgracht 6, Amsterdam: the main building of the Mediamatic Biotoop on the spit between the railway
dike and the Oosterdok, east of NEMO. A brick block of 1957 (BAG pand 0363100012180473, built for the city's bridge
and lock maintenance department, which used the site from 1957 to 2014), two storeys of yellow-grey brick with a
glazed top storey under a thin overhanging roof slab and balconies at both ends; a lower two-storey white-panelled
wing to the east of it; and the glass greenhouses Mediamatic added after moving in (November/December 2014): one
along the street to the west, one between the two wings and along the quay to the south, a small entrance house on
the street between the wings. The Sluisdeurenloods (the lock-door barn about 35 m to the east) and the sheds further
west belong to the same site but are separate buildings and are not drawn.

Sources: OpenStreetMap way 269078485 (building=commercial, start_date 1957, ref:bag as above), whose plan is taken
over, and the greenhouse ways 432923351, 463275851 and 1393776158 (the outline is their union); 3D BAG
(api.3dbag.nl, pand 0363100012180473: the brick block as one roof at 10.7 m above ground, the east wing at 6.6 m,
ground 0.33 m NAP); mediamatic.net (the Biotoop and Dijksgracht 6 pages: the 1957 date, "two storeys" in a 1986
aerial, about 360 m2 of greenhouse added). Photographs seen: mediamatic.net "Dijkspark 6 facade" (2015, the north
front from the dike: brick front with five windows and the house number, the glazed top storey with a rail and the
slab overhanging on the east side, the long low gabled greenhouse to the west with its ridge along the street, the
white wing set back to the east behind a small greenhouse), the waterside view of August 2015 (the south end with
the lettering on the brick, the top storey's balcony, a gabled greenhouse with its gable to the quay), and the 1986
aerial (before the greenhouses).

Published: the plan (OpenStreetMap from BAG), the 3D BAG roof heights 10.7 m and 6.6 m. Estimated from the photograph
of the north front, scaled by its width of 12 m: brick walls 7.3 m, glazed storey 7.3 to 10.2 m, slab 10.2 to
10.7 m overhanging about 0.4 to 0.6 m, balconies about 1.5 m deep at both ends; greenhouses 3.6 to 5 m with low
gabled roofs.

`along` runs east (bearing 80.9) along the street front of the brick block from its north-west corner
(52.376624, 4.913060); `out` runs square to it, south towards the Oosterdok. The brick block is along 0 to 12, out
0 to 22.5; the pin (along 6.2, out 1.8) stands just inside its north front.
"""

OUTLINE_PTS = [(0.0, 0.0), (12.0, 0.0), (23.9, -0.1), (24.2, 1.9), (24.2, 28.0), (0.7, 28.0), (0.7, 22.5),
               (0.0, 22.5), (0.0, 6.6), (-17.6, 6.8), (-17.7, 3.7), (-15.4, 3.7), (-15.5, 0.4)]

EAST_WING = [(12.0, 5.1), (16.6, 5.1), (16.6, 2.0), (24.2, 1.9), (24.2, 24.3), (16.9, 24.3), (16.9, 12.2),
             (11.9, 7.1)]


def draw(h):
    s = h.site(80.9, 52.376624, 4.913060)
    part = h.part
    p = [
        # the 1957 brick block, two storeys
        part(s.box(0, 12, 0, 22.5), 0, 7.3),
        # the glazed top storey, with balconies at the north and south ends
        part(s.box(0.3, 11.7, 1.5, 21.0), 7.3, 10.2),
        # its thin roof slab, overhanging
        part(s.box(-0.4, 12.5, 1.0, 21.6), 10.2, 10.7),
        # the white two-storey east wing
        part(s.ring(EAST_WING), 0, 6.6),
        # greenhouse along the street to the west, ridge along the street
        part(s.box(-17.6, 0, 0.3, 6.7), 0, 3.8, 0.9, 'gabled'),
        # greenhouse between the wings, running through to the quay, gable to the south
        part(s.box(11.9, 16.9, 9.0, 28.0), 0, 5.0, 1.4, 'gabled'),
        part(s.ring([(11.9, 7.1), (16.9, 12.2), (16.9, 9.0), (11.9, 9.0)]), 0, 3.8),
        # the lower greenhouse strip along the quay
        part(s.box(0.7, 11.9, 22.5, 28.0), 0, 3.6, 0.8, 'gabled'),
        part(s.box(16.9, 24.2, 24.3, 28.0), 0, 3.6, 0.8, 'gabled'),
        # the entrance greenhouse on the street between the wings, and its strip in front of the east wing
        part(s.box(12.0, 16.6, 0, 5.1), 0, 3.8, 0.8, 'gabled'),
        part(s.box(16.6, 23.9, -0.1, 1.95), 0, 3.0),
    ]
    g = [
        '########...',
        '.#.#.#.#...',
        '.#######...',
        '.#######...',
        '.#######...',
        '.########..',
        '.##########',
        '.##########',
    ]
    return {'o': [s.ring(OUTLINE_PTS)], 'p': p, 'v': 170.9, 'g': g}
