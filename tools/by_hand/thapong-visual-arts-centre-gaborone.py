"""Thapong Visual Arts Centre, Gaborone Village, Gaborone: a single-storey colonial-era house, once a residence for
colonial officials (a thesis caption calls it the old Resident Commissioner's house), given to the centre by the
National Museum and Art Gallery in 1999 and refitted as its gallery in 2013-14 (architect and date of the house not
published).

Which building: OpenStreetMap names this outline "Thapong Visual Arts Centre" (way 449858844, amenity=arts_centre),
and the record's pin lies on it. It is the largest of the compound's roofs, a U open to the east: a long arm on the
south road, an arm slanting north-north-west on the west side and an arm running east-north-east on the north, all
under hipped red roofs in the Bing view (grey-purple in the older Esri view), with a lower lean-to in the courtyard
angle along the north arm and a small flat-roofed piece on the east end of the south arm. OSM's outline has the right
shape but is drawn to the walls and a little narrow; the plan here is traced from the Esri and Bing views (Esri is
the sharper) and moved about 3 m east and 1 m north so it sits on OSM's outline and roads. The C& photograph of the
centre (a white house under a red corrugated hipped roof with two patterned chimneys, verandah posts, a sign on the
road) and the State Department's description (timber floors, pressed-steel ceilings, a verandah on two sides, an
L-shaped open workspace behind) fit it, but the photograph's viewpoint could not be fixed, so it may show the
neighbouring hipped bungalow to the north-east, which OSM tags as the café (the café was built new in front of the old
gallery in 2014; the six new studios are probably the grey gabled block to the east). Neither neighbour is drawn.

Published: single storey, the verandah on two sides, the corrugated hipped roof and chimneys (photograph). Estimated:
the plan, from the satellite views (south arm about 22 m by 9 m, west arm about 8 m wide, north arm about 7.5 m wide,
the whole about 34 m east to west and 29 m north to south); eaves 3.4 m and ridges 5.8 m, from a single storey under a
roof of about 25 degrees; the chimneys' places, from two pale specks on the south arm's roof.

`along` runs east, `out` runs south, both in metres from the pin.
"""

# Corners in metres, (east, north) from the pin, traced from the satellite views.
NW, SW, SE_OUT, SE_IN = (-7.5, 0.7), (0.6, -16.6), (22.7, -16.6), (22.7, -7.6)
SW_IN, NW_IN = (5.2, -7.6), (2.6, -1.9)
NE_OUT, NE_IN = (12.5, 12.6), (15.9, 6.1)


def draw(h):
    s = h.site(90.0)
    part = h.part

    def ring(*pts):
        return s.ring([(e, -n) for e, n in pts])

    p = []
    # Three arms under hipped roofs, mitred where they meet.
    p.append(part(ring(SW, SE_OUT, SE_IN, SW_IN), 0, 5.8, 2.4, 'hipped'))       # south arm, on the road
    p.append(part(ring(NW, SW, SW_IN, NW_IN), 0, 5.8, 2.4, 'hipped'))           # west arm
    p.append(part(ring(NW, NE_OUT, NE_IN, NW_IN), 0, 5.6, 2.2, 'hipped'))       # north arm
    # The lean-to in the courtyard angle, along the north arm's inner side (about 3.5 m deep).
    ux, uy = 0.899, 0.438        # along the north arm, west to east
    nx, ny = 0.438, -0.899       # into the courtyard
    a, b = NW_IN, (14.9, 4.1)
    p.append(part(ring(a, b, (b[0] + 3.5 * nx, b[1] + 3.5 * ny), (a[0] + 3.5 * nx, a[1] + 3.5 * ny)), 0, 3.0, 0.6, 'skillion'))
    # The small flat-roofed piece on the east end of the south arm.
    p.append(part(ring((22.7, -15.6), (26.4, -15.6), (26.4, -7.6), (22.7, -7.6)), 0, 3.2))
    # Two chimneys standing above the south arm's roof.
    for e, n in ((5.7, -9.6), (8.2, -10.2)):
        p.append(part(ring((e - 0.4, n - 0.4), (e + 0.4, n - 0.4), (e + 0.4, n + 0.4), (e - 0.4, n + 0.4)), 3.4, 7.0))

    outline = ring(NW, NE_OUT, NE_IN, NW_IN, SW_IN, SE_IN, (26.4, -7.6), (26.4, -15.6), (22.7, -15.6), SE_OUT, SW)
    # Its mark: the house under its hipped roof, two chimneys, verandah posts.
    g = [
        '..#....#...',
        '..#....#...',
        '..#######..',
        '.#########.',
        '###########',
        '.#.#...#.#.',
        '.#.#.#.#.#.',
        '.#.#.#.#.#.',
        '###########',
    ]
    # Opens looking north-north-east, from the south-west corner, on the south and west arms.
    return {'o': [outline], 'p': p, 'v': 30, 'g': g}
