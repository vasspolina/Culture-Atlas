"""Art Gallery of South Australia, North Terrace, Adelaide: between the South Australian Museum (west) and the
University of Adelaide (east). The Elder Wing by C. E. Owen Smyth, Classical Revival, opened 7 April 1900; the North
Terrace front rebuilt in 1936 with an open Doric portico; a three-storey addition on the north side in 1962; a large
extension in 1996 (the West Wing and the north block with its curved roof). State Heritage listed.

Sources: English Wikipedia (dates, architect, the 1936 portico, the 1962 and 1996 extensions); OpenStreetMap way
205173204 (building, "Art Gallery of South Australia", Wikidata Q705557), whose outline matches the Esri World
Imagery aerial to about 3 m (the imagery sits about 3 m east of it) and is kept; the aerial for the roofs; Wikimedia
Commons photographs "Main entrance of the Art Gallery of South Australia (028A5161)" (the front, square on),
"Art Gallery of South Australia in Adelaide, 2026 (028A2638)" (the front at night), "Art Gallery of South Australia in
Adelaide, May 2026 (DSCF7149)" (the front from the south-west) and "Art Gallery of South Australia exterior, January
2026" (from the south-west across the forecourt: the West Wing's sandstone box, the curved roof behind, and a
pedimented pavilion on the Elder Wing's west side).

The front: six Doric columns between end antae under an entablature lettered with the gallery's name and a pediment,
an attic rising behind the pediment, and a lower bay on each side. The aerial shows behind it a flat-roofed block of
galleries, 30 by 64 m, carrying two rows of raised lantern roofs (one long one with ridged skylights on the east), then
the north block (curved white roof with solar panels), the West Wing (two flat roofs with long skylights), and at the
north-west the Radford Auditorium (dark gabled roofs) with a white folded roof south of it.

Published: none of the heights or plan dimensions was found. Estimated: front heights scaled from the square-on
photograph, taking the facade as 30.1 m wide (the mapped front): steps 0.8 m, columns to 11.0 m, entablature to
13.1 m, pediment apex 17.6 m, attic 16.1 m, side bays 12.5 m; the gallery block 11.5 m with lanterns to 14 m; the
West Wing 13.5 m and the north block 13 m with its curved roof to 17 m (from the January 2026 photograph); the link,
the folded roof and the auditorium 9 to 11 m. Plan positions of the lanterns, the curved roof and the skylights are read
from the aerial and shifted 3 m west onto the mapped outline.

Frame: h.site(87.5) at the south-west corner of the mapped outline on North Terrace: `along` runs east along the
front, `out` runs south from it, so a point `n` metres north of the front has out = -n. The helper B() takes north
distances.
"""

SW = (-34.920957, 138.603824)

# OpenStreetMap way 205173204 in the frame, as (along, north) in metres.
OUTLINE = [(0.0, 0.0), (30.1, 0.2), (29.6, 70.1), (24.6, 70.1), (24.5, 76.4), (30.9, 76.4), (31.1, 95.7),
           (-6.3, 95.9), (-6.5, 109.7), (-5.5, 109.8), (-5.6, 108.7), (6.8, 108.8), (6.8, 113.5), (9.5, 113.6),
           (9.4, 120.9), (13.6, 121.0), (13.5, 127.7), (9.9, 127.6), (9.8, 128.9), (5.8, 128.9), (5.9, 130.1),
           (-5.7, 130.1), (-5.6, 120.5), (-24.7, 120.3), (-24.6, 107.5), (-19.1, 107.6), (-19.0, 99.4),
           (-24.1, 99.4), (-23.8, 73.5), (-0.5, 73.7)]


def draw(h):
    s = h.site(87.5, *SW)
    part = h.part
    p = []

    def R(pts):
        return s.ring([(a, -n) for a, n in pts])

    def B(a0, a1, n0, n1):
        return s.box(a0, a1, -n1, -n0)

    def across(ring, base, top, roof, shape='gabled'):
        """A roof whose ridge runs across the longer side."""
        return [[ring], base, top, roof, shape, None, 1]

    o = [R(OUTLINE)]

    # The North Terrace front (1936): side bays, the wall behind the portico, steps, antae, six Doric columns,
    # the entablature, the pediment and the attic behind it.
    p.append(part(B(0, 3.6, 0, 10), 0, 12.5))
    p.append(part(B(26.5, 30.1, 0, 10), 0, 12.5))
    p.append(part(B(3.6, 26.5, 3.5, 10), 0, 12.5))
    p.append(part(B(3.6, 26.5, 0, 3.5), 0, 0.8))
    p.append(part(B(3.6, 4.7, 0, 3.5), 0.8, 11.0))
    p.append(part(B(25.4, 26.5, 0, 3.5), 0.8, 11.0))
    for a in (5.9, 9.55, 13.2, 16.9, 20.55, 24.2):
        p.append(part(s.circle(a, -1.0, 0.6, 12), 0.8, 11.0))
    p.append(part(B(3.6, 26.5, 0, 3.5), 11.0, 13.1))
    p.append(part(B(3.4, 26.7, 3.5, 10), 12.5, 16.1))
    p.append(across(B(3.6, 26.5, 0, 10), 13.1, 17.6, 4.5))

    # The Elder Wing's galleries (1900) behind the front, flat behind a parapet.
    p.append(part(R([(0, 10), (30.0, 10), (29.6, 70.1), (24.6, 70.1), (24.5, 73.7), (-0.5, 73.7)]), 0, 11.5))
    # Raised lantern roofs: a west row of five, an east row of four and a long ridged skylight.
    for n0, n1 in ((64, 70.5), (54, 61.4), (37, 51.6), (26.7, 35.2), (16.2, 24.2)):
        p.append(part(B(1.5, 14.3, n0, n1), 11.5, 14.0, 1.0, 'hipped'))
    for n0, n1 in ((64, 69.8), (54, 61.4), (16.9, 23.0), (10.5, 14.4)):
        p.append(part(B(16.7, 28.5, n0, n1), 11.5, 14.0, 1.0, 'hipped'))
    p.append(part(B(19.2, 28.5, 24.7, 52.5), 11.5, 13.8))
    # The pedimented pavilion on the west side, near the north end.
    p.append(part(B(-0.5, 2.0, 57, 70), 0, 12.5))
    p.append(across(B(-0.5, 2.0, 57, 70), 12.5, 14.8, 2.3))

    # The north block (1962 and 1996) and its curved roof.
    p.append(part(R([(-0.5, 73.7), (24.5, 73.7), (24.5, 76.4), (30.9, 76.4), (31.1, 95.7), (-0.5, 95.8)]), 0, 13.0))
    p.append(part(B(-0.4, 30.6, 75.6, 92.7), 13.0, 17.0, 4.0, 'round'))

    # The West Wing (1996): a sandstone box with two long skylights, and the lower link to the old building.
    p.append(part(R([(-23.8, 73.5), (-13.0, 73.6), (-13.0, 95.9), (-6.3, 95.9), (-6.4, 120.5), (-24.7, 120.3),
                     (-24.6, 107.5), (-19.1, 107.6), (-19.0, 99.4), (-24.1, 99.4)]), 0, 13.5))
    p.append(part(B(-19.5, -16.5, 77, 97), 13.5, 14.5))
    p.append(part(B(-19.5, -16.5, 104, 119), 13.5, 14.5))
    p.append(part(B(-13.0, -0.5, 73.6, 95.9), 0, 10.0))

    # North-west: the white folded roof and the Radford Auditorium under dark gabled roofs.
    p.append(part(B(-6.3, 6.8, 95.9, 108.8), 0, 9.0))
    p.append(part(R([(-5.6, 108.7), (6.8, 108.8), (6.8, 113.5), (9.5, 113.6), (9.4, 120.9), (13.6, 121.0),
                     (13.5, 127.7), (9.9, 127.6), (9.8, 128.9), (5.8, 128.9), (5.9, 130.1), (-5.7, 130.1)]), 0, 7.5))
    p.append(part(B(-5.6, 6.8, 108.8, 130.1), 7.5, 11.0, 3.5, 'gabled'))

    g = ["....###....",
         "..#######..",
         "###########",
         "###########",
         "#.#.#.#.#.#",
         "#.#.#.#.#.#",
         "#.#.#.#.#.#",
         "#.#.#.#.#.#",
         "###########"]
    return {'o': o, 'p': p, 'v': 357.5, 'g': g}
