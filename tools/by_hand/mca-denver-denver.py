"""MCA Denver (Museum of Contemporary Art Denver), 1485 Delgany Street at 15th Street (David Adjaye, opened 2007).

The record's pin (39.753, -104.999) sits by Union Station, about 500 m north-east of the museum; the building is drawn
where it stands, on OpenStreetMap's outline of it (way 296415802, "Michelle & Mike Fries Building", with the museum
mapped as a building:part on the same ring, way 633496452). That ring is right: a box about 22 m by 32 m, its short
side on Delgany Street, its long side on 15th Street, with a small jog in the long side on the alley to the south-west.
From two photographs on Wikimedia Commons ("Museum of Contemporary Art, Denver.jpg", from the 15th and Delgany corner,
and "Museum of Contemporary Art, Denver (1).jpg", from the alley): a dark grey glass box, a darker glazed ground
storey under the panelled upper body, a rooftop pavilion (the roof-garden cafe) under a thin overhanging roof slab,
and a timber-clad box that cantilevers out of the alley side at the upper floor. Published: the 27,000 sq ft floor area
and the rooftop cafe (Wikipedia); OSM gives 12 m and three levels. Estimated from the photographs: the box to 14 m, the
ground storey 4.5 m, the pavilion to 17 m with its slab to 17.6 m, the timber box from 8 m to 12.5 m, projecting 5.5 m.
`along` runs north-west along the alley side from the building's south corner (Delgany Street end); `out` runs
north-east, into the building, towards 15th Street.
"""

RING = [[-105.0042494, 39.752159], [-105.0040697, 39.7522965], [-105.0043356, 39.7524958], [-105.0045373, 39.7523499],
        [-105.0044024, 39.7522443], [-105.0043786, 39.7522607], [-105.0042494, 39.752159]]


def draw(h):
    s = h.site(311, 39.752159, -105.0042494)
    part = h.part
    p = []
    # The glass box: a darker ground storey and the panelled body above it, on the mapped ring.
    p.append(part(RING, 0, 4.5))
    p.append(part(RING, 4.5, 14.0))
    # The timber-clad box cantilevered over the alley at the upper floor.
    p.append(part(s.box(3, 13, -5.5, 0.5), 8.0, 12.5))
    # The roof-garden pavilion near the Delgany end, under its thin overhanging roof.
    p.append(part(s.box(3, 13, 5, 16), 14.0, 17.0))
    p.append(part(s.box(1.5, 15, 3, 18.5), 17.0, 17.6))
    g = ['..#######..',
         '...#####...',
         '...#####...',
         '###########',
         '###########',
         '###########',
         '###########',
         '###########',
         '#.........#',
         '#.#.#.#.#.#',
         '###########']
    return {'o': [RING], 'p': p, 'v': 240, 'g': g}
