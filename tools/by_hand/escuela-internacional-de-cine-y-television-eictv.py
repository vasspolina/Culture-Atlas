"""Escuela Internacional de Cine y Televisión (EICTV), Finca San Tranquilino, San Antonio de los Baños, Cuba
(opened 15 December 1986 on the grounds of a former farm estate; no architect is published).

The record stands for the school, a boarding campus of separate low blocks, not for one building. Its pin falls in the
open meadow about 150 m west of the teaching blocks, inside the campus that OpenStreetMap maps as way 329913656
("Escuela Internacional de Cine y Televisión", start_date 1986-12-15). Every building OpenStreetMap maps inside that
area is drawn: the teaching group to the north-east (a 4-storey block, a 3-storey block, a 2-storey block and the
one-storey wings that join them), the studios and workshops to its west and north, and the guest blocks ("Hospedaje
EICTV"), the restaurant and the apartments along the drive to the south-west.

Sources: OpenStreetMap (api 0.6, map call around the pin): building outlines and levels: way 326846243 (4 levels),
483139293 (3 levels), 326846246 and 326846247 "Hospedaje EICTV" (4 levels), 326846256 and 569631299 (2 levels),
483139290 "Estudio TV", 483139291 "Clínica Médica", 686853451 "El Rápido", 686852650 "El Rancho", 686855359
"Ranchón" (building=roof). The Esri World Imagery aerial (zoom 18) matches the outlines to a few metres, except
way 483139294, the one-storey wing running south from the 3-storey block, which the aerial shows about 9 m further
west; it is moved there. The aerial also shows the joining wing of way 483139292 as a lower, separate roof from
its long block; the two are split here. Photographs seen: EcuRed's "Escuela_Internacional_de_Cine_y_TV.jpg" (the
entrance: a white block of three storeys whose ground floor is recessed under the floor above, red bands at the
floor lines) and
"EICTV_después_del_huracán.jpg" (a 4-storey block with louvred windows behind trees). Wikimedia Commons has no
photograph of the campus.
Published: nothing about heights or dimensions. From OpenStreetMap: the storey counts above. Estimated: every height,
at about 3.3 m a storey for the prefabricated blocks; the one-storey wings, studios, sheds and huts from the aerial's
short shadows; the hipped roofs of the apartments (red tile on the aerial) and of the two thatched huts.

Frame: the outlines are OpenStreetMap's [lon, lat] rings, used as they are; h.site(0) at the teaching group
(22.9174, -82.5408), `along` north and `out` east, is only used to move the south wing.
"""

LAT, LON = 22.9174, -82.5408

# (OpenStreetMap way, ring [lon, lat], top m, roof m, roof shape)
BUILDINGS = [
    # teaching group
    (326846243, [[-82.540988, 22.917811], [-82.540989, 22.91768], [-82.539989, 22.917671], [-82.539987, 22.917802]], 13.0, 0, ''),
    (483139293, [[-82.540939, 22.917289], [-82.540198, 22.917283], [-82.540199, 22.917198], [-82.54094, 22.917204]], 10.5, 0, ''),
    (483139292, [[-82.541296, 22.917576], [-82.540642, 22.91757], [-82.540644, 22.917455], [-82.541297, 22.917461]], 7.0, 0, ''),
    (483139292, [[-82.540642, 22.91757], [-82.540641, 22.917672], [-82.540549, 22.917672], [-82.540553, 22.917292],
                 [-82.540645, 22.917293], [-82.540644, 22.917455]], 4.5, 0, ''),
    (686853451, [[-82.540827, 22.917422], [-82.540653, 22.917419], [-82.540655, 22.917319], [-82.540829, 22.917321]], 4.0, 0, ''),
    (483139295, [[-82.540727, 22.916882], [-82.540364, 22.916879], [-82.540365, 22.916781], [-82.540728, 22.916784]], 4.5, 0, ''),
    (483139291, [[-82.541328, 22.91785], [-82.541056, 22.917848], [-82.541057, 22.917734], [-82.541329, 22.917736]], 4.0, 0, ''),
    # studios and workshops
    (326846255, [[-82.542124, 22.917854], [-82.54213, 22.917736], [-82.541605, 22.917712], [-82.541598, 22.91783]], 7.0, 0, ''),
    (483139290, [[-82.542235, 22.917914], [-82.542126, 22.917909], [-82.542137, 22.917729], [-82.542245, 22.917734]], 9.0, 0, ''),
    (686854333, [[-82.542802, 22.917796], [-82.542688, 22.917801], [-82.542682, 22.917736], [-82.5428, 22.917727]], 3.5, 0, ''),
    (483139288, [[-82.541697, 22.918588], [-82.541525, 22.918578], [-82.541533, 22.918458], [-82.541507, 22.918456],
                 [-82.541498, 22.918533], [-82.541211, 22.918506], [-82.541222, 22.918406], [-82.541383, 22.918421],
                 [-82.541388, 22.918373], [-82.54186, 22.918417], [-82.541852, 22.918488], [-82.541704, 22.918474]], 5.0, 0, ''),
    (1027079553, [[-82.541505, 22.918298], [-82.541509, 22.918233], [-82.541399, 22.918227], [-82.541394, 22.918291]], 4.0, 0, ''),
    (1027079554, [[-82.541512, 22.918222], [-82.541517, 22.918138], [-82.541398, 22.918132], [-82.541393, 22.918215]], 4.0, 0, ''),
    (1027079555, [[-82.541528, 22.918238], [-82.541539, 22.918159], [-82.541906, 22.918198], [-82.541891, 22.91828]], 5.0, 1.5, 'gabled'),
    # guest blocks, restaurant, huts and apartments along the drive
    (326846246, [[-82.543058, 22.916194], [-82.54306, 22.916108], [-82.542379, 22.916093], [-82.542377, 22.916179]], 13.0, 0, ''),
    (326846247, [[-82.543938, 22.916007], [-82.543939, 22.915931], [-82.543261, 22.915922], [-82.54326, 22.915998]], 13.0, 0, ''),
    (326846248, [[-82.54308, 22.915889], [-82.543081, 22.915827], [-82.542765, 22.91582], [-82.542764, 22.915882]], 4.0, 0, ''),
    (326846245, [[-82.542216, 22.916172], [-82.542225, 22.916], [-82.542109, 22.916], [-82.542096, 22.916175],
                 [-82.542152, 22.916176]], 4.0, 0, ''),
    (686852650, [[-82.543759, 22.916356], [-82.54367, 22.916351], [-82.543676, 22.916267], [-82.543764, 22.916272]], 4.5, 2.0, 'hipped'),
    (686855359, [[-82.541313, 22.916266], [-82.541316, 22.91613], [-82.541397, 22.916129], [-82.541394, 22.916162],
                 [-82.541362, 22.916164], [-82.541361, 22.916262]], 4.5, 2.0, 'hipped'),
    (326846256, [[-82.544735, 22.916216], [-82.54459, 22.916048], [-82.544459, 22.916144], [-82.544604, 22.916312]], 8.5, 2.0, 'hipped'),
    (569631299, [[-82.545071, 22.916416], [-82.544931, 22.916518], [-82.54476, 22.91632], [-82.5449, 22.916217]], 8.5, 2.0, 'hipped'),
]

# The one-storey south wing (way 483139294), moved 9 m west to where the aerial shows it.
SOUTH_WING = [[-82.540564, 22.917191], [-82.540459, 22.91719], [-82.540462, 22.916961], [-82.540566, 22.916962]]
SOUTH_WING_SHIFT = -9.0


def draw(h):
    s = h.site(0, LAT, LON)
    part = h.part
    p, o = [], []
    for _, ring, top, roof, shape in BUILDINGS:
        r = ring + [ring[0]]
        p.append(part(r, 0, top, roof, shape))
        o.append(r)
    wing = s.ring([(a, b + SOUTH_WING_SHIFT) for a, b in (s.of(q) for q in SOUTH_WING)])
    p.append(part(wing, 0, 4.5))
    o.append(wing)
    # Its mark: the entrance block, two banded white storeys over the recessed ground floor.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.#...#...#.',
            '.#...#...#.',
            '###########']
    # Looking north at the entrance side of the teaching group, from the drive and car park to the south.
    return {'o': o, 'p': p, 'v': 0, 'g': mark}
