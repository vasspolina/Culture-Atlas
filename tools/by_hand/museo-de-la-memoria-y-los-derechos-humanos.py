"""Museo de la Memoria y los Derechos Humanos, Matucana 501, Santiago (Mario Figueroa, Lucas Fehr and Carlos Dias,
Estudio America, São Paulo; competition 2007, built 2008-09, opened 11 January 2010).

Sources: the architects' drawings published on ArchDaily ("Memory Museum / Estudio America": the plans at 0.00, -5.95
and -10.60, the plans at 1.70, 6.46 and 11.22, and section A through the Centro Matucana and the museum), the
Spanish Wikipedia article, two Wikimedia Commons photographs ("Museo de la Memoria y los Derechos Humanos.jpg", the
west end from Avenida Matucana; "Museo de la memoria.JPG", the north face over the pools from the sunken plaza),
Esri World Imagery and OpenStreetMap way 80216503.

The museum is one bar, clad in pre-oxidised copper panels on its long north and south faces, that spans the block from
Matucana to Chacabuco over a plaza sunk to -5.95 m; it rests on four concrete cores, two at each end. Each end is a
deep white frame: the copper faces and the roof run on 4.4 m past the glazed end wall, and white louvred walls splay
in from the rim to the glass. Published (scaled off the section and plans): floors at 1.70, 6.46 and 11.22 m above the
street, top at 18.00 m, the bar 77 m by 19 m, the cores 8.9 by 4.3 m, the end frames 4.4 m deep with the splay meeting
the cores 4.9 m in from each face. Estimated: the soffit of the roof's overhang at the rim (16 m, from the photograph)
and the depth of the sill (0.6 m). The plaza, its pools and the glass lift that rises from them lie below the street,
under the model's ground, and are left out.

OpenStreetMap's outline has the right size and bearing; against the imagery and the drawings (the bar's east end sits
over the east edge of the street-level wedge beside Chacabuco) it is a few metres short at the east end, so the bar
here is centred 3.5 m east of it. The pin sits on the bar.

`along` runs east along the bar on a bearing of 86 degrees, from the Matucana end (along = -35) to the Chacabuco end
(along = 42); `out` runs south across it, the north face at out = -9.5, the south face at 9.5.
"""


def draw(h):
    s = h.site(86.0)
    part = h.part
    a0, a1 = -35.0, 42.0          # the bar's ends, Matucana and Chacabuco
    n, so = -9.5, 9.5             # its north and south faces
    under, top = 1.7, 18.0        # the first floor and the roof
    frame = 4.4                   # depth of each end frame
    splay = 4.9                   # where the splayed walls meet the cores, in from each face
    p = []
    # The four cores that carry the bar, seen above the street between the wedges' roofs and the bar's underside.
    for c0, c1 in ((a0 + frame, a0 + 13.3), (a1 - 13.3, a1 - frame)):
        p.append(part(s.box(c0, c1, n + 0.6, n + splay), 0, under))
        p.append(part(s.box(c0, c1, so - splay, so - 0.6), 0, under))
    # The bar between its glazed end walls: three gallery floors under a flat roof.
    p.append(part(s.box(a0 + frame, a1 - frame, n, so), under, top))
    # The end frames: the splayed walls, the sill and the roof's deep overhang, round the recessed glass.
    for end, step in ((a0, 1), (a1, -1)):
        inner = end + step * frame
        p.append(part(s.ring([(end, n), (inner, n), (inner, n + splay)]), under, top))
        p.append(part(s.ring([(end, so), (inner, so - splay), (inner, so)]), under, top))
        p.append(part(s.box(min(end, inner), max(end, inner), n, so), under, under + 0.6))
        p.append(part(s.box(min(end, inner), max(end, inner), n, so), 16.0, top))
    # The ground the bar covers.
    o = s.box(a0, a1, n, so)
    # Its mark: the west end from Matucana, the white frame splaying in to the glass, raised on its cores.
    mark = ['###########',
            '##.......##',
            '#.#.....#.#',
            '#..#####..#',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '#..#####..#',
            '###########',
            '.#.......#.',
            '.#.......#.']
    # From the northwest, over the plaza: the copper north face and the framed Matucana end.
    return {'o': [o], 'p': p, 'v': 140, 'g': mark}
