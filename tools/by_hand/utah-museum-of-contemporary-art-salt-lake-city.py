"""Utah Museum of Contemporary Art, 20 South West Temple, Salt Lake City (FFKR Architects, completed 1978 as the Salt
Lake Art Center, opened there in 1979, together with Abravanel Hall next door; to close in June 2027 and be demolished
in July 2027 for the new sports and entertainment district).

The museum holds its own building: a right-angled triangle in plan on the south-east of the Abravanel Hall block, its
long side facing north-east onto the plaza at South Temple and West Temple, its two square sides on the south and the
west. A narrow link joins it to the hall on the west, but the two are separate buildings (OpenStreetMap maps them as one
outline, "Abravanel Hall", with the museum as one building:part of 2 levels). The galleries are partly sunk below the
plaza, so the building stands low. Sources: the Wikimedia Commons photograph "Utah Museum of Contemporary Art.jpg" (the
entrance front: a low brick wall with the door and a glazed prism skylight in front of a tall brick block) and Esri
World Imagery (one flat roof over most of the triangle, a lower glazed tip at the south-east corner).

Published: architect and dates. The plan is OpenStreetMap's part (sides about 61.6 m and 61.5 m), checked against the
aerial view. Estimated from the photograph (the door about 2.7 m): the main block 11 m above the plaza, the entrance
wing at the tip 5 m, the glass prism rising 4 m above it. The edge between block and tip (along = 47) is read from
the aerial view.

`along` runs east along the south side from the south-west corner (the origin), `out` runs south, so the west side is
along = 0, the south side out = 0, and the long side to the plaza joins (61.6, 0) and (0, -61.5). The pin stands on
the building, near the south-east tip.
"""

A = 61.6   # the south side
O = 61.5   # the west side
CUT = 47.0  # where the tall block ends and the low entrance tip begins
TOP = 11.0
LOW = 5.0


def hyp(a):
    """out of the long side at along a."""
    return -O * (1 - a / A)


def draw(h):
    s = h.site(90, 40.7681241, -111.8949309)
    part = h.part
    outline = s.ring([(0, 0), (A, 0), (0, -O)])
    p = []
    # The tall block over most of the triangle.
    p.append(part(s.ring([(0, 0), (CUT, 0), (CUT, hyp(CUT)), (0, -O)]), 0, TOP))
    # The low entrance wing at the south-east tip.
    p.append(part(s.ring([(CUT, 0), (A, 0), (CUT, hyp(CUT))]), 0, LOW))
    # The glazed prism skylight on the entrance wing, against the tall block.
    p.append(part(s.box(CUT, CUT + 6.0, -8.0, -1.5), LOW, LOW + 4.0, 4.0, 'gabled'))
    g = ['...........',
         '......#####',
         '.....######',
         '..#..######',
         '.##.#######',
         '###########',
         '#....######',
         '#.##.######',
         '#.##.######',
         '###########',
         '...........']
    return {'o': [outline], 'p': p, 'v': 225, 'g': g}
