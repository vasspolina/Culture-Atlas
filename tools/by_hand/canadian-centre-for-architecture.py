"""Canadian Centre for Architecture, 1920 rue Baile, Montreal (Peter Rose with Phyllis Lambert and Erol Argun,
1985-89), wrapped round Shaughnessy House (William T. Thomas, 1874).

Sources: OpenStreetMap's outlines (way 21280708, the new building; way 1073073556, Shaughnessy House, Wikidata
Q23739295; way 1073073557, the link between them), which match the aerial photograph on Wikimedia Commons ("Canadian
Centre for Architecture (aerial).jpg", taken from the south-west over boulevard René-Lévesque) and the views of the rue
Baile front ("Centre canadien architecture rue Baile.JPG", "CCA - Exterior 2015-11-18.jpg") and of the house from the
boulevard ("Centre Canadien Architecture - 2025-12-08 - 01.jpg"). Published: the 12,000 m2 building, the U plan round
the house, grey limestone and aluminium. Estimated from the photographs: every height (the new building about 14 m to
its parapet on rue Baile, a storey of basement windows, two tall storeys and an attic band; the house's stone walls to
about 12.5 m and its mansard to about 17.5 m), the place and size of the glazed pyramids on the roof, and the glazed
hipped roof over the curved end of the west wing. The ground falls towards the boulevard; the model stands on one level.

`along` runs north-east along the rue Baile front from the building's west corner (91 m long); `out` runs south-east,
towards boulevard René-Lévesque: the Baile bar is out 0 to 24, the wings run out to about 46, and the house fills the
court between them.
"""


def draw(h):
    s = h.site(39.8, 45.4908324, -73.5792234)
    part = h.part
    p = []
    # The new building, as OpenStreetMap outlines it: the bar on rue Baile and the two wings that reach towards the boulevard.
    west = [(-5.7, 7.4), (-0.1, 7.2), (0.0, 0.0), (15.9, 0.0), (15.9, 24.1), (15.7, 29.7), (11.3, 29.6), (11.3, 45.7),
            (-4.1, 45.8), (-4.3, 28.4), (-2.7, 28.2), (-2.8, 25.7), (-3.4, 23.6), (-5.2, 23.5)]
    bar = [(15.9, 0.0), (91.2, -0.1), (91.9, 23.9), (15.9, 24.1)]
    east = [(72.4, 24.1), (88.6, 24.1), (88.6, 28.4), (90.0, 28.3), (90.0, 45.0), (74.4, 45.1), (73.9, 30.4), (72.7, 30.3)]
    top = 14.0
    p.append(part(s.ring(bar), 0, top))
    p.append(part(s.ring(west), 0, top))
    p.append(part(s.ring(east), 0, top))
    # The curved stone end of the west wing, its blank drum to the boulevard, under a glazed hipped roof.
    p.append(part(s.ring([(-2.0, 45.0), (9.3, 45.0), (9.2, 47.1), (7.2, 48.0), (3.9, 48.6), (0.3, 48.2), (-2.0, 47.1)]), 0, top))
    p.append(part(s.box(-2.5, 9.8, 30.5, 45.0), top, 18.5, 4.0, 'hipped'))
    # The round bay at the end of the east wing.
    p.append(part(s.circle(80.8, 45.0, 4.0, 24), 0, top))
    # The glazed pyramids on the roof.
    for a, o, w in ((5.0, 14.0, 5.0), (34.0, 13.0, 6.0), (45.0, 13.0, 6.0), (56.0, 13.0, 6.0)):
        p.append(part(s.box(a - w / 2, a + w / 2, o - w / 2, o + w / 2), top, top + 2.6, 2.6, 'pyramidal'))
    # The low link from the bar to the house.
    p.append(part(s.box(32.1, 49.6, 24.0, 28.5), 0, 8.0))
    # Shaughnessy House: the stone body under its mansard, two pavilions on the front to the boulevard, a lower bay with a
    # glazed round roof on the west and a porch on the east.
    p.append(part(s.box(32.2, 59.7, 28.4, 44.5), 0, 17.5, 5.0, 'mansard'))
    for a0, a1 in ((33.8, 39.3), (51.3, 57.8)):
        p.append(part(s.box(a0, a1, 40.0, 46.3), 0, 18.5, 5.5, 'mansard'))
    p.append(part(s.box(25.7, 32.3, 33.9, 43.6), 0, 8.0))
    p.append(part(s.circle(28.6, 44.0, 3.2, 16), 0, 7.5, 2.5, 'dome'))
    p.append(part(s.box(59.8, 62.5, 33.7, 43.9), 0, 4.0))
    # The ground covered: the new building, the link and the house, as OpenStreetMap outlines them.
    cca = [(0.0, 0.0), (91.2, -0.1), (91.9, 23.9), (88.6, 23.9), (88.6, 28.4), (90.0, 28.3), (90.0, 45.0), (84.7, 45.0),
           (84.0, 46.9), (82.5, 48.3), (80.2, 48.9), (78.3, 48.1), (77.0, 46.4), (76.8, 45.1), (74.4, 45.1), (73.9, 30.4),
           (72.7, 30.3), (72.4, 24.1), (15.9, 24.1), (15.7, 29.7), (11.3, 29.6), (11.3, 45.7), (9.3, 45.8), (9.2, 47.1),
           (7.2, 48.0), (3.9, 48.6), (0.3, 48.2), (-2.0, 47.1), (-2.0, 45.8), (-4.1, 45.8), (-4.3, 28.4), (-2.7, 28.2),
           (-2.8, 25.7), (-3.4, 23.6), (-5.2, 23.5), (-5.7, 7.4), (-0.1, 7.2)]
    link = [(32.2, 28.5), (32.1, 24.0), (49.5, 23.9), (49.6, 28.4)]
    house = [(59.7, 28.4), (32.2, 28.5), (32.3, 34.0), (25.7, 33.9), (25.9, 43.3), (29.6, 44.1), (33.8, 44.7), (35.2, 46.2),
             (37.5, 46.2), (39.3, 44.7), (51.3, 44.2), (52.7, 44.7), (54.3, 45.9), (56.6, 46.3), (58.8, 44.7), (60.0, 44.5),
             (60.0, 43.9), (62.5, 43.9), (62.4, 33.7), (59.8, 33.7)]
    # Its mark: the house's mansard and pavilions between the two grey wings, as seen from the boulevard.
    mark = ['...##.##...',
            '..#######..',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#####.##']
    # Seen from boulevard René-Lévesque: the camera looks north-west at the house framed by the wings.
    return {'o': [s.ring(cca), s.ring(link), s.ring(house)], 'p': p, 'v': 310, 'g': mark}
