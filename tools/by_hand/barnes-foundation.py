"""Barnes Foundation, 2025 Benjamin Franklin Parkway, Philadelphia (Tod Williams Billie Tsien Architects with Ballinger;
built 2009 to 2012, opened 19 May 2012).

The building is a long bar beside the Parkway: the limestone-clad Gallery wing on the Parkway (south-west) side, which
holds the re-created Merion galleries round a small enclosed garden; the L-shaped Pavilion wing (auditorium, temporary
exhibitions, cafe, offices) along the entry (north-east) side and across the south-east end; between them the Light
Court, roofed by the translucent glass light box that runs the length of the building and cantilevers about 18 m over
the terrace at the north-west end (Architectural Record, 2012). Sources for the massing: the architects' drawings
published by ArchDaily (Section A-A north/south, Section B-B east/west, the Parkway and north elevations), Esri World
Imagery at zoom 19 (the green Pavilion roof, the light box, the garden court in the Gallery roof) and Wikimedia
Commons photographs: "Barnes Foundation - Philadelphia.jpg" (from the east, across the reflecting pool), "Barnes
Philly 1.JPG" (the Gallery wing's limestone walls), "Barnes Foundation (53574516274).jpg" (the entry walk) and "The
Barnes Foundation in Philadelphia (by MyWikiBiz).jpg" (the cantilevered light box from the north-west car park).
No heights are published as figures. They are measured from the drawings, whose printed scale bars do not match the
drawings; the scale is taken from the light box's length in OpenStreetMap (86 m), which the drawn cantilever (18 m)
and the Pavilion's south-east leg (13 m) both confirm: the stone walls about 12 m above grade, the light box's top
19.5 m, its soffit over the terrace about 10 m. The garden court's length along the bar is estimated from the aerial.
The outline is OpenStreetMap's (way 183620616), which fits the imagery and the drawings, the terrace under the
cantilever included. Positions are in metres from the pin, which stands inside the Light Court: `along` runs
north-west with the Parkway (bearing 313.6), `out` runs north-east, to the entry side.
"""

OUTLINE = [(-36.6, 21.7), (51.5, 21.7), (51.5, 8.0), (62.5, 8.1), (62.5, -6.0), (44.4, -6.2), (44.5, -21.6),
           (-22.0, -21.6), (-21.9, -6.2), (-23.3, -6.3), (-23.4, -10.3), (-36.5, -10.3)]


def draw(h):
    s = h.site(313.6)                 # along = north-west, with the Parkway; out = north-east
    part = h.part
    p = []
    # The Gallery wing on the Parkway side, cut round the enclosed gallery garden.
    g0, g1, go0, go1 = -13.0, -7.0, -18.6, -8.9      # the garden court
    p.append(part(s.box(-22.0, g0, -21.6, -6.2), 0, 12.2))
    p.append(part(s.box(g1, 44.4, -21.6, -6.2), 0, 12.2))
    p.append(part(s.box(g0, g1, -21.6, go0), 0, 12.2))
    p.append(part(s.box(g0, g1, go1, -6.2), 0, 12.2))
    # The L-shaped Pavilion wing: the long arm on the entry side and the leg across the south-east end.
    p.append(part(s.box(-36.6, 51.5, 8.0, 21.7), 0, 11.8))
    p.append(part(s.box(-36.5, -23.3, -10.3, 8.0), 0, 11.8))
    # The Light Court between the wings, under the glass light box that rises above both.
    p.append(part(s.box(-23.3, 44.4, -6.1, 8.0), 0, 19.5))
    # The light box's cantilever over the north-west terrace.
    p.append(part(s.box(44.4, 62.5, -6.1, 8.0), 10.0, 19.5))
    o = [s.ring(OUTLINE)]
    # Its mark: the Parkway elevation, the hollow glass box riding over the stone bar and reaching past its end.
    mark = ['#########..',
            '#.......#..',
            '#########..',
            '..#########',
            '..#########',
            '..#########',
            '..#########']
    # Seen from the Parkway to the south-west, a little from the west, so the stone Gallery wing faces the viewer
    # and the light box's cantilever shows at the north-west end.
    return {'o': o, 'p': p, 'v': 60, 'g': mark}
