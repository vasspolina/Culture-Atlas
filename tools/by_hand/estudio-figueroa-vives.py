"""Estudio Figueroa-Vives, Calle 21 No. 303, between H and I, apartments 1 and 2, El Vedado, Havana: the studio-gallery
that the curator Cristina Vives and the photographer José A. Figueroa opened in their own flat in 1995. The flats are
in a modernist apartment block of the 1950s (architect and date not found) on the south-east side of Calle 21, at the
corner of Calle I, facing Parque Víctor Hugo across the street; the Norwegian Embassy (No. 307) is the next house to the
south-west, which fits the studio calling the embassy its neighbour.

The block, as the photograph shows it: four storeys under a flat roof. A ground floor in pink stucco, partly set back
behind the white upper floors, with the entrance under them; three white upper storeys with louvred windows, a stack of
balconies with railings left of centre, and on the south-west end a bay of deep balconies across its whole width.
On the roof, stair and water-tank housings (seen from above).

Sources: the studio's site (address, aptos. 1 y 2) and its own Google My Maps point (-82.38713, 23.13848, on the street
in front of this block), whose placemark carries the one photograph used: the street front from Calle 21, the south-west
end at the right; OpenStreetMap (way 429399707, building=yes, no name or height; the Norwegian Embassy, way 349678180,
Calle 21 No. 307, next door); Esri World Imagery (the roof covers the whole mapped outline; the block's shadow is far
longer than the two-storey embassy's).

Published: nothing but the address. The mapped outline is believable and kept: 34 m along Calle 21 and 23 m deep.
Estimated from the photograph: four storeys, ground floor 3.4 m, upper floors 3.0 m, roof at 12.4 m, parapet 13.0 m;
the bay and balcony widths; the roof housings from the aerial picture. The facade beyond the photograph's left edge
(the north-east third, towards Calle I) is drawn plain.

`along` runs north-east along the Calle 21 front, from the block's west corner (along = 0, beside the embassy) to the
corner of Calle I (along = 34); `out` runs south-east, into the block, so the block lies at positive out and the street
at negative out. The record's pin is the OpenStreetMap shop node placed at the corner of Calle H, about 55 m south-west
of this block, in front of No. 309.
"""
import math

OUTLINE = [[-82.38718, 23.1383083], [-82.3870347, 23.1381511], [-82.3867809, 23.1383496], [-82.3869261, 23.1385067],
           [-82.38718, 23.1383083]]
W = OUTLINE[0]        # front, south-west end (beside the embassy)
N = OUTLINE[3]        # front, Calle I corner

GROUND = 3.4
FLOOR = 3.0
ROOF = GROUND + 3 * FLOOR      # 12.4
PARAPET = ROOF + 0.6


def draw(h):
    k = math.cos(math.radians(W[1])) * 111320
    bearing = math.degrees(math.atan2((N[0] - W[0]) * k, (N[1] - W[1]) * 111320))
    s = h.site(bearing, W[1], W[0])
    part = h.part
    L = s.of(N)[0]                                     # about 34 m of front
    D = s.of(OUTLINE[1])[1]                            # about 23 m deep
    p = []

    # Ground floor: set back 2 m under the south-west bay (the entrance), flush elsewhere.
    p.append(part(s.box(0, 10, 2.0, D), 0, GROUND))
    p.append(part(s.box(10, L, 0, D), 0, GROUND))
    # The white upper floors over the whole plan.
    p.append(part(s.box(0, L, 0, D), GROUND, ROOF))
    # The parapet: a thin rim along the front and the sides.
    p.append(part(s.box(0, L, 0, 0.4), ROOF, PARAPET))
    p.append(part(s.box(0, 0.4, 0, D), ROOF, PARAPET))
    p.append(part(s.box(L - 0.4, L, 0, D), ROOF, PARAPET))
    p.append(part(s.box(0, L, D - 0.4, D), ROOF, PARAPET))

    # South-west bay: deep balcony slabs across its width on the three upper floors.
    for i in range(3):
        z = GROUND + i * FLOOR
        p.append(part(s.box(0.3, 9.7, -1.4, 0), z - 0.25, z))
        p.append(part(s.box(0.3, 9.7, -1.4, -1.25), z, z + 1.0))       # railing
    # Left-of-centre balcony stack (seen from the street): narrower slabs.
    for i in range(3):
        z = GROUND + i * FLOOR
        p.append(part(s.box(19.0, 24.5, -1.1, 0), z - 0.2, z))
        p.append(part(s.box(19.0, 24.5, -1.1, -0.95), z, z + 1.0))

    # Roof housings: stair and lift house near the middle, water tanks beside it.
    p.append(part(s.box(14.5, 19.5, 9.0, 14.0), ROOF, ROOF + 2.8))
    p.append(part(s.box(20.5, 23.5, 10.0, 13.0), ROOF, ROOF + 1.8))
    p.append(part(s.box(9.5, 12.5, 10.0, 13.0), ROOF, ROOF + 1.8))

    return {
        'o': [OUTLINE],
        'p': p,
        'v': round((bearing + 90) % 360),
        'g': [
            '...........',
            '...........',
            '###########',
            '#.#.##.####',
            '###########',
            '#.#.##.####',
            '###########',
            '#.#.##.####',
            '###########',
            '#.##.###..#',
            '#.##.###..#',
        ],
    }
