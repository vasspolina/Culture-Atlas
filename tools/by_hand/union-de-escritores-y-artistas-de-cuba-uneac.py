"""Unión de Escritores y Artistas de Cuba (UNEAC), Havana: an organisation, drawn as its head office, the former house
of the banker Juan Gelats, Calle 17 No. 351 at the corner of Calle H, Vedado. UNEAC has held it since 1961; the pin
stands on it. A neoclassical villa of about 1917 to 1920 (sources give both years), credited to the architects
Rafecas y Toñarely, set back in a garden on the south-east side of Calle 17.

Two storeys over a raised ground floor, white, with a flat roof behind a balustrade. The garden front, towards Calle
17, has a rounded central bay that rises the full height, with an arched door, a balcony at the upper floor and a
curved balustrade on top, reached by wide steps. Behind the front block the house narrows (a notch on the south-west
side) and ends in a lower rear wing. A small structure stands on the roof near the middle.

Sources: OpenStreetMap (way 350175824, "UNEAC", official name Unión Nacional de Escritores y Artistas de Cuba,
amenity arts_centre; its outline is used as it is; the UNEAC bar El Hurón Azul and the Nicolás Guillén monument are
mapped beside it); EcuRed (photograph "Sede de la UNEAC", the rounded entrance bay and steps seen from the garden);
Diario de Cuba and Cubanet for owner, date, address and architects; Esri World Imagery (zoom 19: the flat grey roof,
the curved parapet of the bay, the rooftop structure; the front part of the outline is under tree canopy).

Published: owner, address, architects, date (1917 or 1920). Plan: the mapped outline. Estimated from the photograph
and the aerial view: the podium 1.2 m, the roof at 10.5 m with a 0.8 m balustrade, the rear wing at 9 m, the bay
2.8 m in radius standing about 2.8 m out from the front wall, the rooftop structure to 13 m.

`along` runs south-west along the Calle 17 front, from the north corner (along 0) to the west corner (along 18.6);
`out` runs north-west, out of the front towards Calle 17, so the house lies at negative out (down to out -33).
"""
import math

N_CORNER = [-82.3893093, 23.1394042]
OUTLINE = [[-82.3894488, 23.1392975], [-82.3894195, 23.1392652], [-82.3894423, 23.1392478],
           [-82.3893743, 23.1391727], [-82.3892804, 23.1391936], [-82.3892419, 23.1391511],
           [-82.3893104, 23.1390987], [-82.3892671, 23.1390508], [-82.3891031, 23.1391763],
           N_CORNER, [-82.3894488, 23.1392975]]

PODIUM = 1.2
ROOF = 10.5
RAIL = 11.3
REAR = 9.0


def draw(h):
    k = math.cos(math.radians(N_CORNER[1])) * 111320
    w = OUTLINE[0]
    bearing = math.degrees(math.atan2((w[0] - N_CORNER[0]) * k, (w[1] - N_CORNER[1]) * 111320))
    s = h.site(bearing, N_CORNER[1], N_CORNER[0])
    part = h.part
    front = -2.0             # the front wall; the bay and the podium stand before it
    bay_a, bay_r = 9.3, 2.8
    p = [
        # The raised podium along the front and the wide steps up to the bay.
        part(s.box(0, 18.6, front, 0), 0, PODIUM),
        part(s.box(5.3, 13.3, 0, 1.8), 0, PODIUM / 2),
        # The main block, with its wider north-east side.
        part(s.box(0, 18.6, -15.6, front), 0, ROOF),
        part(s.box(18.6, 21.6, -15.6, -4.7), 0, ROOF),
        # The narrower middle, with its angled north-east side.
        part(s.ring([(0, -15.6), (21.6, -15.6), (12.7, -19.9), (12.7, -26.1), (0, -26.1)]), 0, ROOF),
        # The lower rear wing.
        part(s.box(0, 21.8, -33.0, -26.1), 0, REAR),
        # The rounded entrance bay, full height, and the balustrade on its top.
        part(s.circle(bay_a, front, bay_r, 32), 0, ROOF),
        part(s.arc(bay_a, front, bay_r - 0.35, bay_r, 0, 180), ROOF, RAIL),
        # The balcony round the bay at the upper floor.
        part(s.arc(bay_a, front, bay_r, bay_r + 0.6, 0, 180), 5.4, 5.7),
        part(s.arc(bay_a, front, bay_r + 0.45, bay_r + 0.6, 0, 180), 5.7, 6.6),
        # The roof balustrade round the front block.
        part(s.box(0, bay_a - bay_r, front - 0.35, front), ROOF, RAIL),
        part(s.box(bay_a + bay_r, 18.6, front - 0.35, front), ROOF, RAIL),
        part(s.box(0, 0.35, -15.6, front), ROOF, RAIL),
        part(s.box(18.6, 21.6, -5.05, -4.7), ROOF, RAIL),
        part(s.box(21.25, 21.6, -15.6, -4.7), ROOF, RAIL),
        # The small structure on the roof.
        part(s.box(10.0, 13.0, -11.0, -8.0), ROOF, 13.0),
    ]
    return {
        'o': [OUTLINE],
        'p': p,
        # The garden front faces north-west, to Calle 17: the camera looks south-east.
        'v': round((bearing + 270) % 360),
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.#########.',
            '.###.#.###.',
            '.###.#.###.',
            '.#########.',
            '..#######..',
            '.#########.',
        ],
    }
