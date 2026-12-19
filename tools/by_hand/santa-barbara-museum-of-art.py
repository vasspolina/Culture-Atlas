"""Santa Barbara Museum of Art, 1130 State Street, Santa Barbara, California: the former Santa Barbara Federal Post
Office (1914; post office until 1932), made a museum in 1941 by David Adler, who simplified its front, and its wings:
the McCormick Gallery (1942, demolished and rebuilt on two storeys in the renovation), the Sterling and Preston Morton
galleries (1963), the Alice Keck Park Wing (1985), the Peck Wing (1998, with the museum store on State Street) and
the Park Wing entrance (2006). The renovation by Kupiec Architects (first two phases finished August 2021) kept the
massing and made the skylights smaller.

The museum is one block on the north-east side of State Street, at the corner of East Anapamu Street. Along State,
from the corner: the two-storey McCormick wing, set back; the post office, a tile-roofed box standing on a podium
with a flight of steps in front; a walled garden with a low dark-roofed porch behind its hedge; and the three-storey
store wing, its top floor a loggia under a tile hipped roof, ending in a lower bay with a balcony and a one-storey
tiled arcade. Behind them run the flat-roofed, skylit galleries.

Sources: OpenStreetMap way 234948900 (an unnamed building with no height or levels; its outline is the block above
and gives the positions along State), the Esri World Imagery aerial (the post office's tile roof as a ring round a flat
centre with a skylight, the flat skylit wings behind, the tile strip along the store wing's front, a white box at the
north corner that OpenStreetMap leaves out), and Wikimedia Commons photographs: "Santa Barbara Museum of Art
exterior", "Santa Barbara Museum of Art (4005663294)" (the Park Wing entrance) and the eight "Santa Barbara Museum Of
Art, State Street and Anapamu Street" views (53926809596 and others), which show the front, the garden wall and the
store wing ("1130" over its door, "Museum Store" in its window). Published: the post office is two and a half storeys
(Architectural Record), the rebuilt McCormick wing two storeys. Estimated from people and doors in the photographs:
every height. The post office's eave is about 10 m above the street and its tiled slope rises about 2.6 m to the flat
centre; the store wing's eave about 11.5 m, its ridge 13.5 m. The back galleries' heights are guesses (9 m); the
aerial shows only that they are flat and skylit. OpenStreetMap stops the back galleries about 3 m short of the post
office's back; the aerial shows them flush with it, and they are drawn flush.

Frame: h.site(132) at the pin: `along` runs south-east down State Street from the Anapamu corner, `out` runs
south-west toward State Street, in metres; the post office's front wall stands at out 4.6.
"""

LAT, LON = 34.42333, -119.70402


def draw(h):
    s = h.site(132, LAT, LON)
    part = h.part
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The 1914 post office: walls to the eave, a tiled hipped slope all round, a flat centre over Ludington Court,
    # and the court's skylight lantern.
    add(-12.2, 12.9, -33.6, 4.6, 0, 10)
    add(-12.2, 12.9, -33.6, 4.6, 10, 12.6, 2.6, 'hipped')
    add(-8.0, 8.6, -29.5, -1.8, 10, 12.6)
    add(-2.5, 2.5, -14.0, -9.0, 12.6, 13.6)
    # Its podium in front: raised terraces behind walls either side, steps between.
    add(-12.2, -7.0, 4.6, 10.5, 0, 1.9)
    add(8.5, 12.9, 4.6, 10.5, 0, 1.9)
    add(-7.0, 8.5, 4.6, 10.5, 0, 0.9)
    # North-west: the McCormick wing (rebuilt, two storeys), and the white box at the north corner with its link.
    add(-19.6, -12.2, -22.2, -1.5, 0, 10)
    add(-19.6, -12.2, -26.3, -22.2, 0, 4.5)
    add(-19.6, -12.2, -33.6, -26.3, 0, 7)
    # The garden between the post office and the store wing: its wall and hedge on State, the dark-roofed porch,
    # and the skylit gallery behind it.
    add(12.9, 25.0, 9.7, 10.5, 0, 2.4)
    add(12.9, 25.0, -2.5, 1.7, 0, 4.0)
    add(12.9, 25.0, -17.0, -2.5, 0, 9)
    add(14.0, 20.0, -16.5, -2.5, 9, 10)
    # The flat skylit galleries behind, to the post office's back line, with their long skylight.
    add(12.9, 36.6, -33.6, -17.0, 0, 9)
    add(36.6, 44.5, -27.4, -17.0, 0, 9)
    add(14.0, 36.0, -31.0, -24.0, 9, 10)
    # The store wing on State: three storeys, the top a loggia under a tiled hipped roof, flat behind; then the lower
    # bay with the balcony, and the one-storey tiled arcade in front of it.
    add(25.0, 38.0, 3.5, 12.3, 0, 13.5, 2.0, 'hipped')
    add(25.0, 38.0, -17.0, 3.5, 0, 11.5)
    add(38.0, 44.5, -17.0, -2.0, 0, 11.5)
    add(38.0, 44.5, -2.0, 3.5, 0, 9.5)
    add(38.0, 44.5, 3.5, 12.3, 0, 5.2, 0.9, 'hipped')

    o = [s.ring([(-12.2, 4.6), (12.9, 4.6), (12.9, 1.7), (25.0, 1.7), (25.0, 12.3), (44.5, 12.3), (44.5, -27.4),
                 (36.6, -27.4), (36.6, -33.6), (-19.6, -33.6), (-19.6, -1.5), (-12.2, -1.5)])]
    # Its mark: the post office's front, the tiled roof over a plain wall and three arched doors on the podium.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '##.##.##.##',
            '###########']
    # Seen from State Street, looking north-east at the front.
    return {'o': o, 'p': p, 'v': 42, 'g': mark}
