"""Institute of Contemporary Art, 25 Harbor Shore Drive, Fan Pier, Boston (Diller Scofidio + Renfro, opened 2006).

A gallery box on the top floor that runs out from the land towards the harbour and cantilevers past the three floors
below it, over the harbourwalk, to the water's edge. Under the cantilever the wooden grandstand steps rise from the
harbourwalk to the theatre's glass front, and the Mediatheque hangs from the box's underside as a stepped wedge whose
window looks down at the water. The ICA Watershed in East Boston is a separate site and is not drawn.

Sources: the plans of the first and fourth floors and three building sections published by ArchDaily (2018, from the
architects), Esri World Imagery at zoom 19, and photographs on Wikimedia Commons: "2017 Institute of Contemporary Art
from Boston Harbor.jpg" and "ICA Boston at night.jpg" (the north-west side, the water end on the left: the floating
box, the grandstand under it, the Mediatheque, the grey screen on the roof) and "Institute of Contemporary Art,
Boston, and Harborwalk.JPG" (under the cantilever, looking along the harbourwalk). OpenStreetMap maps the building as
one 45 by 41 m square, smaller than the box.

Published: the cantilever is 80 ft (24 m), carried by four trusses 175 ft long and 24 ft deep; the box's underside is
about 40 ft above the harbourwalk. From the drawings (dimensioned floor heights of 15 ft 2 in, the gallery floor at
+45 ft 6 in, 21 ft 10 in from it to the roof, and the 12 ft column grid): the box 54.8 m long, 44.0 m wide at the land
end and 38.8 m at the water end, its north-west side slanting; its underside at 12.1 m, its roof at 21.2 m, thirteen
skylight monitors across it to 22.8 m; the three lower floors 31 m deep under the land end; the grandstand 14 m deep,
rising to 4.6 m; the Mediatheque reaching down to 8.9 m. The box's place and slant agree with the imagery to within a
metre. Estimated from the photographs: the rooftop screen, along 13 to 45 m, 13 m wide, to 26.5 m.

`along` runs from the land end (along = 0, Harbor Shore Drive) north-east towards the harbour (the water end is at
along = 54.8); `out` runs square to it, south-east: the straight south-east side is at out = 0 and the building lies at
negative out, the north-west side (the harbourwalk along Fan Pier) at out = -44 at the land end.
"""


def draw(h):
    s = h.site(29.7, 42.352587, -71.042918)        # the box's south corner, at the land end
    part = h.part
    L, NE, NW0, NW1 = 54.76, 52.7, -44.0, -38.8   # box length on the south-east side; the north corner; the north-west side's ends

    def nw(a, inset=0.0):
        """The north-west side at `along` a (it slants), moved in by `inset`."""
        return NW0 + (NW1 - NW0) * a / NE + inset

    def strip(a0, a1, o0, inset=0.0):
        """A piece of the box between along a0 and a1, from out o0 to the slanted north-west side."""
        return s.ring([(a0, o0), (a1, o0), (a1, nw(a1, inset)), (a0, nw(a0, inset))])

    box = [(0, 0), (L, 0), (NE, NW1), (0, NW0)]
    soffit, roof, mon = 12.1, 21.2, 22.8
    p = []
    # The three lower floors under the land end; the ground floor set back behind the entrance ramp on the north-west.
    p.append(part(s.ring([(0.5, 0), (31.5, 0), (31.5, -33.4), (0.5, -43.5)]), 0, 4.6))
    p.append(part(strip(0.5, 31.5, 0, 0.3), 4.6, soffit))
    # The grandstand: wide wooden steps rising from the harbourwalk to the theatre's glass front.
    for i in range(5):
        a1 = 45.8 - i * 2.86
        p.append(part(strip(31.5, a1, -14.8, 0.6), i * 0.92, (i + 1) * 0.92))
    # The Mediatheque: a stepped wedge under the box, its lowest end towards the water.
    for a0, a1, z in ((32.5, 35.5, 11.3), (35.5, 38.5, 10.5), (38.5, 41.5, 9.7), (41.5, 44.6, 8.9)):
        p.append(part(s.box(a0, a1, -24.2, -16.5), z, soffit))
    # The gallery box, cantilevered over all of it.
    p.append(part(s.ring(box), soffit, roof))
    # Thirteen skylight monitors across the roof, one to each bay of the 12 ft grid.
    for n in range(2, 15):
        g = 1.5 + (n - 1) * 3.66
        p.append(part(strip(g - 0.3, g + 1.3, -0.8, 0.8), roof, mon))
    # The grey screen round the plant on the roof's middle spine.
    p.append(part(s.box(13.0, 45.0, -27.0, -14.0), roof, 26.5))
    # The ground it covers: the box's outline, which reaches over the harbourwalk to the water.
    o = s.ring(box)
    # Its mark: the side view, the box floating over the steps, the Mediatheque under it, the floors at the land end.
    mark = ['...####....',
            '###########',
            '###########',
            '###########',
            '.##...#####',
            '..#...#####',
            '.....######',
            '....#######',
            '...########']
    # Seen from Fan Pier, looking south-east at the north-west side, the water end on the left, as in the photographs.
    return {'o': [o], 'p': p, 'v': 119.7, 'g': mark}
