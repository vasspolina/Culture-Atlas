"""Chabot Museum, Museumpark 11, Rotterdam (G.W. Baas and L. Stokla, 1938; built as Villa Kraaijeveld).

A white Nieuwe Bouwen villa: a flat-roofed block of a raised ground floor and one upper floor, with a three-storey strip
on its north side over the entrance, and on the roof a glazed pavilion under a thin overhanging slab, a pergola and a
grey metal-clad stair and plant housing. The garden (south) facade, towards Museumpark, carries the curved forms it is
known for: a low curved terrace wall, a cantilevered first-floor balcony with a solid curved parapet, and above it a
curved slab at roof level, all rounded at their west ends. Sources: OpenStreetMap way 54087760 (BAG outline, tagged
Chabot Museum) for the plan, which matches the photographs; Wikimedia Commons photographs "Rotterdam museumpark11",
"Rotterdam Chabot Museum seen from the southwest", "... seen from the west", "Rotterdam - Chabot Museum" and
"2025ChabotMuseum" (the entrance). nl.wikipedia for the architects and date. No published heights or dimensions were
found: every height (main parapet 9.2 m, north strip 12.0 m, roof pavilion slab 12.9 m, balcony 4.0 to 5.8 m, roof
slab 7.7 to 8.6 m, terrace wall 1.4 m) and the 3.3 m projection of the curved forms are estimated from the west-facade
photograph against the 10 m width of the outline; the extent of the tall north strip and of the pergola is estimated.
The low building to the north-east (way 255339594) is not part of the villa and is not drawn; the flagpole is left out.
`along` runs west-south-west (bearing 249) along the south garden facade from its south-east corner; `out` runs
north-north-west into the house, so the curved balconies lie at negative out.
"""
import math


def draw(h):
    s = h.site(249, 51.9146967, 4.472469)
    part = h.part
    p = []

    def rounded(a0, a1, depth):
        # A strip in front of the south facade, out -depth..0, from a0 to a1, its west end (a1) rounded.
        r = depth / 2
        c = a1 - r
        pts = [(a0, 0), (a0, -depth), (c, -depth)]
        pts += [(c + r * math.sin(math.pi * i / 12), -r - r * math.cos(math.pi * i / 12)) for i in range(1, 12)]
        pts += [(c, 0)]
        return s.ring(pts)

    # The main block: raised ground floor and first floor, flat roof terrace.
    p.append(part(s.box(0, 15.1, 0, 10.0), 0, 9.2))
    # The north strip: three storeys over the entrance in its west part (set back 2.4 m from the west front)...
    p.append(part(s.box(6.1, 12.7, 10.0, 13.3), 0, 12.0))
    # ...and two storeys east of it, ending in the rounded bay at the north-east corner.
    bay = [(0, 10.0), (6.1, 10.0), (6.1, 13.3), (4.1, 13.3)]
    bay += [(4.1 - 2.7 * math.sin(math.pi / 2 * i / 6), 13.3 + 1.9 * math.sin(math.pi * i / 12)) for i in range(1, 7)]
    bay += [(0, 13.3)]
    p.append(part(s.ring(bay), 0, 9.2))
    # The curved forms of the garden front: terrace wall, first-floor balcony, the slab at roof level.
    p.append(part(rounded(0.0, 13.1, 3.3), 0, 1.4))
    p.append(part(rounded(2.1, 12.1, 3.3), 4.0, 5.8))
    p.append(part(rounded(0.5, 12.3, 3.3), 7.7, 8.6))
    # On the roof: the glazed pavilion at the west end under its overhanging slab, the pergola and the grey housing.
    p.append(part(s.box(9.1, 14.6, 2.5, 9.5), 9.2, 12.3))
    p.append(part(s.box(8.6, 15.4, 1.5, 10.0), 12.3, 12.9))
    p.append(part(s.box(3.1, 8.6, 1.5, 9.0), 11.5, 11.8))
    p.append(part(s.box(3.1, 5.1, 7.5, 10.0), 9.2, 11.6))

    # The ground the house covers, as OpenStreetMap outlines it.
    o = s.ring([(0, 0), (15.1, 0), (15.1, 10.0), (12.7, 10.0), (12.7, 13.3)] + bay[3:]
               + [(0, 10.0)])
    # Its mark: the garden front, the roof pavilion with its slab, the curved roof slab, balcony and terrace wall.
    mark = ['######.....',
            '.#...#..##.',
            '###########',
            '.##########',
            '##.#.#.#.##',
            '.#########.',
            '..########.',
            '##.#.#.#.##',
            '##########.',
            '.#########.',
            '###########']
    # Seen from the south-west, as in most photographs: the camera looks north-east at the garden front and the west end.
    return {'o': [o], 'p': p, 'v': 30, 'g': mark}
