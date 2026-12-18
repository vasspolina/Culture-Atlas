"""Residenztheater (Neues Residenztheater), home of the Bayerisches Staatsschauspiel, Max-Joseph-Platz 1, Munich
(Karl Hocheder, facade, with Adolf Linnebach for the stage, 1949 to 1951, on the site and outer walls of the old
Residenztheater destroyed in the war; auditorium remodelled by Alexander von Branca 1988 to 1991; foyer by Konstantin
Grcic 2011).

The theatre stands in the north-east corner of Max-Joseph-Platz, between the Nationaltheater (south) and the east end
of the Koenigsbau of the Residenz, which houses the Bavarian Academy of Fine Arts (north-west). OpenStreetMap outlines it
(way 373820851, address Max-Joseph-Platz 1, the same block the Residenztheater node sits in) as a clean rectangle 76.3 m
deep and 47.2 m wide whose south-east corner is cut out by the low link along the Nationaltheater's north side; only the
southern 25 m of its west end faces the square, the rest of that end backs onto the Academy. That outline is kept.

Sources: Wikipedia (de) for architects, dates and the facade (seven portals below a continuous glass front on slender
steel posts, a set-back upper floor of six windows with a mezzanine); Wikimedia Commons photographs of the front
("2019-01-26 Residenztheater Muenchen.jpg", "Residenztheater - Munich.JPG", "Muenchen Residenztheater.jpg",
"Residenztheater 2019, Foto- Simon Koy.jpg") and the aerial view from the east-south-east ("Muenchen - Nationaltheater
(Luftbild).jpg"), which shows behind the grey-roofed front block a large red hipped block and, further back, a stepped
red-roofed stage house with a raised box. Published: the plan (from the outline, 25 m of facade), seven portals, six
upper windows. Estimated from the photographs, scaled by the 25 m front: the steps to 1 m, the glass front to 10.5 m, the
main cornice to 17.5 m, the front roof to 21.5 m; behind it the auditorium block to 19 m with a hipped roof to 24 m; the
stage house to 20 m with a raised fly box to 26 m under a low roof to 28.5 m; the service wings along the Residenz to
15 m. Where the auditorium ends and the stage begins, and the width of each, are guesses from the aerial view.
`along` runs east-south-east from the front on Max-Joseph-Platz to the back towards Marstallplatz; `out` runs
south-south-west, so the building lies at negative `out`, its south side (against the Nationaltheater) at 0.
"""


def draw(h):
    s = h.site(105.5, 48.1399313, 11.5789856)     # the south-west corner of the front, by the Nationaltheater
    part = h.part
    p = []
    # The front block, across the whole width: two storeys of portals and glass front, then the set-back upper floors
    # to the cornice and a low hipped metal roof.
    p.append(part(s.box(0, 14.6, -47.2, 0), 0, 10.5))
    p.append(part(s.box(1.0, 14.6, -47.2, 0), 10.5, 17.5))
    p.append(part(s.box(1.0, 14.6, -47.2, 0), 17.5, 21.5, 4.0, 'hipped'))
    # The steps before the seven portals on Max-Joseph-Platz.
    p.append(part(s.box(-2.2, 0, -24.0, -1.0), 0, 0.5))
    p.append(part(s.box(-1.1, 0, -24.0, -1.0), 0.5, 1.0))
    # The corner beside the Nationaltheater behind the front block.
    p.append(part(s.box(14.6, 27.0, -9.5, 0), 0, 17.0))
    # The auditorium block under a red hipped roof.
    p.append(part(s.box(14.6, 45.0, -37.0, -9.5), 0, 19.0))
    p.append(part(s.box(14.6, 45.0, -37.0, -9.5), 19.0, 24.0, 5.0, 'hipped'))
    # The stage house: lower hipped wings round a raised fly box.
    p.append(part(s.box(45.0, 76.3, -40.0, -9.5), 0, 17.0))
    p.append(part(s.box(45.0, 76.3, -40.0, -9.5), 17.0, 20.5, 3.5, 'hipped'))
    p.append(part(s.box(48.0, 66.0, -35.0, -13.0), 17.0, 26.0))
    p.append(part(s.box(48.0, 66.0, -35.0, -13.0), 26.0, 28.5, 2.5, 'hipped'))
    # The service wings along the Residenz on the north side, white walls under grey roofs.
    p.append(part(s.box(14.6, 76.3, -47.2, -37.0), 0, 13.0))
    p.append(part(s.box(14.6, 76.3, -47.2, -37.0), 13.0, 15.0, 2.0, 'hipped'))
    # The ground it covers, as OpenStreetMap outlines it (way 373820851).
    o = [[11.5790754, 48.1401478], [11.579155, 48.1403396], [11.5793453, 48.1403044], [11.5794308, 48.1402886],
         [11.5800475, 48.1401747], [11.5801455, 48.1401565], [11.5800101, 48.1398302], [11.5793693, 48.1399486],
         [11.5793353, 48.1398666], [11.5789856, 48.1399313], [11.5790308, 48.1400402], [11.5790754, 48.1401478]]
    # Its mark: the front, a low roof over six upper windows, the glass front and the portals on their steps.
    mark = ['..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.........#',
            '#.........#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The front faces west-north-west onto Max-Joseph-Platz: the camera looks east-south-east at it.
    return {'o': [o], 'p': p, 'v': 105, 'g': mark}
