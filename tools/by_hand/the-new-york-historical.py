"""The New York Historical (New-York Historical Society), 170 Central Park West, between West 76th and 77th Streets.

Central block by York & Sawyer, 1902-08; end pavilions on 76th and 77th Streets by Walker & Gillette, 1937-38; the Tang
Wing on West 76th Street by Robert A.M. Stern Architects, opened June 2026, on the service yard west of the old building.

Sources: OpenStreetMap's footprint (relation 3606825, height 35.8 m); RAMSA's application to the Landmarks Preservation
Commission (15 June 2021): the south elevation along 76th Street, a section through the new wing's gallery window with
its levels (Level 1 is 5'-1 3/4" above the curb, Level 5 at 67'-1"), a north-south section and massing views of the
building before and after; the Commons photograph of the Central Park West front by David Shankbone and a street view
from Central Park West looking south in the same application. Published: the levels above, the frontage and depth
(the footprint), five storeys for the new wing. Read off the drawings (estimates, scaled from the section's levels):
the cornice at about 20 m, the slate roof to about 23 m, the 1938 stack tower about 36.5 m (OSM's 35.8 m agrees) with a
bulkhead to about 40 m; the new wing's street wall about 19.7 m, its upper storey set back about 3 m and rising to
about 24 m, its depth about 21 m, then a sunken garden to the apartment house on 77th Street. Where the stack tower
stands along the rear wall is estimated from the massing views.

`along` runs up Central Park West from the corner of 76th Street (0) to 77th Street (62.2); `out` is negative going
west, into the block, from the Central Park West front (0). The old building is 52.7 m deep on 76th Street and 45.2 m on
77th; the Tang Wing fills 76th Street from out -52.7 to -83.4, where No. 15 West 76th Street begins.
"""


def draw(h):
    s = h.site(28.8, 40.7789429, -73.9741696)
    part = h.part
    p = []
    # The old building: the front block under the slate roof, to the cornice at 20 m, the roof to 23.2 m.
    p.append(part(s.box(0, 62.2, 0, -37.6), 0, 23.2, 3.2, 'mansard'))
    # The skylight lantern in the middle of the roof.
    p.append(part(s.box(20, 42, -11, -27), 23.2, 25.0, 1.8, 'hipped'))
    # The rear of the 77th Street pavilion, and the rear of the 76th Street pavilion with the service bay.
    p.append(part(s.box(37.3, 62.2, -37.6, -45.2), 0, 20.8))
    p.append(part(s.box(0, 28, -37.6, -52.7), 0, 21.5))
    # The stack tower, rebuilt by RAMSA, standing up behind the roof, with its bulkhead.
    p.append(part(s.box(13, 28, -38.8, -52.7), 21.5, 36.5))
    p.append(part(s.box(17, 24, -38.8, -43.8), 36.5, 40.3))
    # Rooftop plant on the old roof, seen in the elevation.
    p.append(part(s.box(6, 13, -30, -37), 23.2, 24.6))
    # The Tang Wing: the granite street wall to the old cornice line, the upper storey set back, a stair head at the west end.
    p.append(part(s.box(0, 20.7, -52.7, -83.4), 0, 19.7))
    p.append(part(s.box(3.2, 17.5, -52.7, -83.4), 19.7, 24.2))
    p.append(part(s.box(3.2, 9.5, -77.5, -83.4), 24.2, 26.0))
    # The ground the building covers: OpenStreetMap's outline (without its small light court) and the new wing.
    o = s.ring([(0, 0), (0, -83.4), (20.7, -83.4), (20.7, -52.7), (28, -52.7), (28, -37.6), (37.3, -37.6),
                (37.3, -45.2), (62.2, -45.2), (62.2, 0)])
    # Its mark: the Central Park West front, the colonnade between solid end pavilions, the stack tower behind the roof.
    mark = ['..###......',
            '..###......',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###########',
            '#####.#####']
    # Seen from Central Park, a little south of the building: the camera looks west-northwest at the front and 76th Street.
    return {'o': [o], 'p': p, 'v': 305, 'g': mark}
