"""Flint Institute of Arts, 1120 East Kearsley Street, Flint, Michigan, in the Flint Cultural Center (the Enos and Sarah
DeWaters Art Center, Smith, Hinchman & Grylls, 1958; later gallery wings; renovation and new front by Frederick Fisher
and Partners, 2005-2006; the Contemporary Craft Wing on the east side and the covered Art School courtyard, also
Fisher, opened 21 April 2018).

A low, flat-roofed complex of about 150,000 sq ft (Wikipedia) that grew by additions round the 1958 building. Toward
Kearsley Street it shows Fisher's long glazed front with bands of coloured brick and glass, the name in large letters
and an entrance canopy with a glass box over it; the Art School wing stands to the south-west, the craft wing with its
skylight strips to the east.

Sources: OpenStreetMap way 481135613 "Flint Institute of Arts" (outline only, no heights, drawn before the front was
added); the Esri World Imagery aerial, from which every footprint here is taken, to about 1 m; photographs: Wikimedia
Commons "Flint fia.JPG" and "Flint July 2018 13 (Flint Institute of Arts).jpg" (the Kearsley Street front), and
Frederick Fisher and Partners' project photographs (the front from the north-west, the south-west entrance, the walled
sculpture court). Published: the floor area; the craft wing's 8,565 sq ft, skylit and high-ceilinged, on the east
side; the Art School courtyard of 3,960 sq ft, roofed over in 2016-2018 (flintarts.org). Estimated: every height.
The front is about 8 m (scaled from the patio umbrellas and doors in the photographs); the sculpture court's walls
about 6.5 m; the dark-roofed core is drawn at that height; the white-roofed gallery blocks inside it are drawn a little
higher, and the craft wing higher still for its high ceilings, but the aerial does not show their heights.

Frame: h.site(63) at the pin: `along` runs east-north-east with the Kearsley Street front, `out` runs south-south-east
away from the street; metres. The front's face is at out = -55.
"""


def draw(h):
    s = h.site(63)
    part = h.part
    p = []
    # The core: dark-roofed one-storey blocks of 1958 and later.
    p.append(part(s.box(-43, 33, -46, -19), 0, 6.5))
    p.append(part(s.box(-30, 31, -19, 53), 0, 6.5))
    # White-roofed gallery blocks inside the core, and the small block on the south.
    p.append(part(s.box(-28, 4, -19, 25), 6.5, 8.5))
    p.append(part(s.box(4, 23, -16, 32), 6.5, 8.5))
    p.append(part(s.box(-17, 7, 26, 40), 6.5, 7.5))
    # The Kearsley Street front (2006): the glazed, coloured bar along the street.
    p.append(part(s.box(-40, 20, -55, -46), 0, 8.0))
    # The glass box over the entrance and the canopy that reaches out over the drive.
    p.append(part(s.box(-18, -10, -57, -50), 8.0, 9.5))
    p.append(part(s.box(-16, -9, -63, -55), 3.6, 4.4))
    p.append(part(s.box(-15, -14.4, -62.5, -61.9), 0, 3.6))
    # The walled sculpture court at the north-east corner: walls only, open to the sky.
    for box in ((20, 50, -56, -55.3), (49.3, 50, -55.3, -47), (20, 20.7, -55.3, -46)):
        p.append(part(s.box(*box), 0, 6.5))
    # The Contemporary Craft Wing (2018) on the east side, skylit, with high ceilings.
    p.append(part(s.box(31, 52, -47, 32), 0, 9.0))
    # The Art School to the south-west, two storeys, round its courtyard; the courtyard roofed over in 2018.
    p.append(part(s.box(-82, -43, -30, -21), 0, 8.0))
    p.append(part(s.box(-93, -52, -21, 17), 0, 8.0))
    p.append(part(s.box(-52, -30, -21, -4), 0, 6.0))
    p.append(part(s.box(-52, -30, -4, 16), 0, 7.0))
    outline = [(-40, -55), (20, -55), (20, -56), (50, -56), (50, -47), (52, -47), (52, 32), (31, 32), (31, 53),
               (-30, 53), (-30, 16), (-52, 16), (-52, 17), (-93, 17), (-93, -21), (-82, -21), (-82, -30), (-43, -30),
               (-43, -46), (-40, -46)]
    # Its mark: the long low front, the raised glass box over the entrance, the canopy, the coloured bands.
    mark = ['.......##..',
            '###########',
            '#.##.###...',
            '#.##.##.###',
            '#.##.##.###',
            '###########']
    # Seen from Kearsley Street: the camera looks south-south-east at the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 153, 'g': mark}
