"""Cinemateca de Cuba: since 20 October 2020 in Alfredo Guevara's former house, Calle 11 No. 806 between 2 and 4,
Vedado, Havana (EcuRed; OnCuba). A small modern house of two storeys under a flat roof slab that overhangs the walls,
the lower floor half sunk below the garden with a ramp down at its south-west end, set back behind a front garden and
an iron fence; its patio (the "patio de Alfredo", used for open-air screenings) lies beside it on the north-east. The
architect and the date of the house are not published.

Sources: EcuRed and OnCuba for the address, the move, the small hall El Megano and the large patio; the CubaCine
photograph of the street front printed by OnCuba (the two-storey white box with two grille panels on its upper floor,
the overhanging slab, the gate, the garden with a low lattice wall on its right and a three-storey eclectic house
beyond it, a taller block hard against its left side); OnCuba's interior photographs (split levels with short stairs);
OpenStreetMap, whose node "Calle 11 No. 802" (a guest house, the corner house with the pool) fixes the numbering
along this side of the block; and Esri and Bing aerial imagery, which agree with each other: from Calle 2 going
south-west, the corner house with its pool, an orange-roofed house brought forward to the street, an open paved and
planted patio about 10 m wide, then a white flat roof about 12 m wide and 22 m deep, then a narrow red-roofed block.
The white roof, third plot from the corner, with the patio on its north-east side and the taller block on its south-west
side, is the house in the photograph; the OpenStreetMap outlines here (ways 463551150 and 463551151) sit about 4 m
off the roofs and split the house between them, so they are not used.
Published: the address, the patio, the uses. Estimated: everything measured (plan from the imagery, to about a metre)
and every height (the slab at 7.3 m over the street, the lower rear range 6 m), and that the plot is the third from
the corner (from the numbering, the photograph and the imagery together).
`along` runs south-west along Calle 11 from its crossing with Calle 2 (bearing 230.2) and `out` north-west, into the
block; the street's centre line is at out -1, the house front at out 13.
"""


def draw(h):
    s = h.site(230.2, 23.135607, -82.399832)
    part = h.part
    p = []
    # The house: the two-storey block at the front, a lower range behind it, the overhanging roof slab.
    p.append(part(s.box(60.5, 71.8, 13.4, 30.5), 0, 6.9))
    p.append(part(s.box(60.0, 72.0, 12.6, 30.8), 6.9, 7.3))
    p.append(part(s.box(61.0, 71.8, 30.5, 35.5), 0, 6.0))
    # The low lattice wall that closes the patio from the front garden.
    p.append(part(s.box(50.5, 60.5, 12.8, 13.2), 0, 1.6))
    o = s.box(50.5, 72.0, 12.6, 35.5)
    # Its mark: the street front, the slab over the upper floor with its two grille panels, the lower floor below.
    mark = ['###########',
            '.#.......#.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#.......#.',
            '.#########.',
            '.#.......#.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#.......#.',
            '###########']
    # Seen from Calle 11, looking north-west at the street front.
    return {'o': [o], 'p': p, 'v': 320, 'g': mark}
