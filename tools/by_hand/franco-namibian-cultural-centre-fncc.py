"""Franco-Namibian Cultural Centre (FNCC), 118 Robert Mugabe Avenue, Windhoek (foundation stone laid by Sam Nujoma
and Jacques Chirac on 25 June 1998, opened 1 December 2000; paid for by France on land given by Namibia; architect
not found in the sources read).

The centre is one long block running east from Robert Mugabe Avenue, glazed in a dark steel-framed curtain wall over
two storeys, under a thin roof that oversails the glass on the long north side and at the street end. Slender steel
columns stand clear of the glass at the roof's edge, braced by white diagonal struts. The entrance sits about two
thirds of the way along the north front: an open passage through the ground floor with steel-mesh gates lettered
F N C C, between a garden of cacti with the French and Namibian flags and a small red-tiled kiosk. The ground falls
towards the avenue, so at the street end a lower floor with roller doors shows beneath the glass.

Sources: OpenStreetMap way 751007763 (named Franco Namibian Cultural Centre, 118 Robert Mugabe Avenue; the pin is on
it); the footpaths OpenStreetMap maps through the building (the entrance passage) and the steps on both sides; the
Esri World Imagery tiles at zoom 19 (a grey metal roof the size of the mapped outline, the red kiosk at the north
edge); photographs on the centre's site (about-banner2020.jpg, the north front with the entrance and kiosk) and on
museums.com.na (FNCC-Main.jpg, the entrance front looking west along it; FNCC-Gallery-02.jpg, the entrance with the
flags; FNCC-Gallery-04.jpg, the street end with the oversailing roof, struts and roller doors).

Published: nothing on the size. Measured from the mapped outline (which matches the roof on the aerial view): 53.4 m
by 12.3 m, its long side on a bearing of 88 degrees. Estimated from the photographs: the glass walls set in 2.5 m from
the roof's edge on the north side and at the street end; walls 11.4 m high from the lower ground at the street end
(a lower floor of about 3.5 m, then two glazed storeys of about 4 m); the roof plane 0.6 m thick over that; the
entrance passage 5 m wide and 4.5 m high, centred on the mapped footpath; the kiosk 2.6 m square and 3 m high, east
of the entrance (as the photographs show it; the aerial view puts it a few metres further west). The ground is
drawn level, so the walls stand at their full street-end height all along. The diagonal struts are not drawn.

`along` runs east along the north front from its west (street) end, the north-west corner of the mapped outline;
`out` runs south, from the north front into the block.
"""


def draw(h):
    # The north-west corner of the mapped outline (OpenStreetMap way 751007763).
    s = h.site(88.17, -22.5606995, 17.0860616)
    part = h.part
    L, D = 53.37, 12.31
    wall, roof0, roof1 = 11.4, 11.4, 12.0
    p = []
    # The glazed block, set in under the roof on the north side and at the street end; the ground floor is split by
    # the entrance passage, which the upper floors bridge.
    p.append(part(s.box(2.5, 28.2, 2.5, D - 0.3), 0, wall))
    p.append(part(s.box(33.2, L - 0.3, 2.5, D - 0.3), 0, wall))
    p.append(part(s.box(28.2, 33.2, 2.5, D - 0.3), 4.5, wall))
    # The back of the passage, deeper in, so that it reads as a recess rather than a hole.
    p.append(part(s.box(28.2, 33.2, 6.5, D - 0.3), 0, 4.5))
    # The thin roof plane over the whole mapped outline, in three pieces over the three pieces of the block.
    ring = s.box(0, L, 0, D)
    for a0, a1 in ((0, 28.2), (28.2, 33.2), (33.2, L)):
        p.append(part(s.box(a0, a1, 0, D), roof0, roof1))
    # The slender steel columns at the roof's edge: along the north front and across the street end.
    for a in (0.4, 7.0, 13.6, 20.2, 26.8, 34.6, 41.2, 47.6, 53.0):
        p.append(part(s.box(a - 0.15, a + 0.15, 0.25, 0.55), 0, roof0))
    for o in (6.2, 12.0):
        p.append(part(s.box(0.25, 0.55, o - 0.15, o + 0.15), 0, roof0))
    # The red-tiled kiosk beside the entrance.
    p.append(part(s.box(35.0, 37.6, 0.0, 2.4), 0, 3.0))
    # Its mark: the glass front in its steel grid under the oversailing roof, a column at each end, the entrance.
    mark = ['...........',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.#...#.#',
            '#.#.#...#.#',
            '#.#.#...#.#',
            '###########']
    # Looking south-south-east at the north front, with the street end in view.
    return {'o': [ring], 'p': p, 'v': 160, 'g': mark}
