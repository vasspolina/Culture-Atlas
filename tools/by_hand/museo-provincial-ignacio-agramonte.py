"""Museo Provincial Ignacio Agramonte: the former Spanish cavalry barracks (1848, later the Hotel Camaguey) on Avenida
de los Martires No. 2 at the corner of Ignacio Sanchez, La Vigia, Camaguey, just north of the railway station; museum
since 1955. A closed block about 66 by 91 m: single-storey ranges under hipped red-tiled roofs on the north and south,
each turning down the avenue front in an L, and between them on the avenue a two-storey front block whose giant
portico of square fluted pillars carries a plain frieze lettered with the museum's name and the year 1958. Behind the
block the patio is a garden, open on the east to the grounds of the Academia de las Artes Vicentina de la Torre.

Sources: the record (provincial culture portal, EcuRed: barracks, then hotel, then museum; inner garden); the EcuRed
photograph of the avenue front (two storeys of barred windows and balconies behind about ten pillars that rise the full
height to the lettered frieze, the lower tiled range beyond); a visitor photograph of a single-storey arcade of round
arches on the garden; OpenStreetMap ways 320158516, 320158517 and 320158518 (levels 1, 2 and 1), whose outlines make
the footprint; and Esri aerial imagery, which sits about 3 m west and 5 m north of the OpenStreetMap outline and, moved
by that much, lines up with it: tiled hipped roofs on the two L-shaped ranges with hips at the outer corners, a flat
roof with a parapet on the middle block and a darker strip along its avenue side (the portico), and a white strip along
the garden face of the north range (the arcade).
Published: the 1848 barracks, the 1955 opening, the address. Measured from the outline and imagery: the 66 m by 91 m
block, the 13 m deep north and south ranges, the 15 m wide arms on the avenue, the 34 m by 26 m front block. Estimated:
the tiled ranges 6.5 m at the eaves and 9.5 m at the ridge, the front block 12.5 m to the top of its frieze (scaled
from the photograph, two tall storeys and the frieze), the garden arcade 5 m.
`along` runs north up the avenue front (bearing 0) and `out` east into the block, both from the pin, which lies in the
garden patio (along 0, out 0), inside the museum's block.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    box = s.box
    p = []
    # The north range and its arm down the avenue: one-storey barracks under hipped tiles.
    p.append(part(box(37.0, 50.3, -42.9, 21.6), 0, 9.5, 3.0, 'hipped'))
    p.append(part(box(22.0, 44.0, -42.8, -30.0), 0, 9.5, 3.0, 'hipped'))
    # The south range along Ignacio Sanchez and its arm up the avenue.
    p.append(part(box(-41.2, -27.6, -41.9, 24.0), 0, 9.5, 3.0, 'hipped'))
    p.append(part(box(-41.2, -11.0, -42.2, -26.4), 0, 9.5, 3.0, 'hipped'))
    # The two-storey front block on the avenue, flat; the portico and frieze across its west face.
    p.append(part(box(-12.6, 19.8, -38.5, -16.2), 0, 12.0))
    p.append(part(box(-12.6, 19.8, -42.4, -38.5), 0, 12.5))
    # The arcade on the garden face of the north range.
    p.append(part(box(35.0, 37.2, -30.0, 20.0), 0, 5.0))
    # The ground it covers: the three OpenStreetMap outlines joined.
    o = [[-77.916618, 21.3901084], [-77.9159839, 21.3901153], [-77.9159859, 21.3902686], [-77.9159863, 21.3903064],
         [-77.9160465, 21.3903057], [-77.9160456, 21.3902336], [-77.9164694, 21.390229], [-77.9164711, 21.3903666],
         [-77.9163726, 21.3903679], [-77.9163771, 21.3906597], [-77.9164946, 21.3906581], [-77.9165021, 21.3908361],
         [-77.9160033, 21.3908472], [-77.9160055, 21.3909345], [-77.9166348, 21.3909233], [-77.9166274, 21.3906563],
         [-77.916623, 21.3903646]]
    o = [[round(x, 7), round(y, 7)] for x, y in o] + [o[0]]
    # Its mark: the avenue front, the lettered frieze on its square pillars, the low tiled ranges either side.
    mark = ['...........',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '.##.#.#.##.',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the avenue, looking east at the portico.
    return {'o': [o], 'p': p, 'v': 90, 'g': mark}
