"""National Gallery of Iceland (Listasafn Islands), Frikirkjuvegur 7, Reykjavik, on the east bank of Tjornin.

The main building: a freezing plant and ice house of 1916 (designed by Gudjon Samuelsson), later a dance hall, gutted
by fire in 1971, rebuilt and extended to the east by Gardar Halldorsson for the gallery, which moved in in 1987. The
old house is the one known from across the pond: a white block with a hipped roof and three round-arched gables on its
west front, one more on its north side. Behind it the extension: a top-lit hall, four barrel vaults running east and a
flat-roofed block at the back.

Sources: OpenStreetMap way 89661429 (the outline, no heights; the museum node 688998282 stands on it, at the pin);
Esri World Imagery at zoom 19 (the hipped roof and its three west gables, the glazed hall's north-south skylights, the
four barrel vaults and the flat back block with its gridded roof; roofs there lean about 0.3 m per metre of height to
the west); Wikimedia Commons photographs: across the pond ("National Art Gallery of Iceland.jpg", "Iceland - Reykjavik
115 - Frikirkjan Church (6571050117).jpg"), the west front ("Listasafn islands.jpg", "ListasafnRikisins10.JPG") and
from the plaza to the north-west ("Images of Iceland in April 2016 02.JPG", "National Gallery of Iceland.jpg").

Published: nothing in metres. Plan: the mapped outline, kept as it is; the old house is its west part (22.7 m along
the front, 16 m deep), the split between hall, vaults and back block is read from the imagery. Estimated from the
photographs (a walker on the north-west plaza, the eye-level line, and the front's own length): the old walls 9 m to
the cornice, the arched gables 4.6 m wide with crowns at 11.5 m, the hip ridge 13.5 m; the glazed hall about 10 m;
the vaults 12 m; the back block 12.5 m (least sure: only its roof is seen).

`along` runs north-north-east (bearing 9.9) up the west front, from its south corner at along = -11.5 to its north
corner at 11.2; `out` runs east-south-east, away from the pond, the west front at out = -8.5, the back at about 47.
The origin is the pin.
"""

# The mapped outline (OpenStreetMap way 89661429) as (along, out) in metres from the pin.
OUTLINE = [(11.2, -8.5), (11.3, 7.6), (9.5, 7.6), (9.5, 11.2), (9.1, 12.0), (8.6, 12.4), (7.7, 12.5), (7.1, 11.8),
           (7.4, 11.0), (7.9, 10.5), (8.6, 10.4), (8.6, 7.5), (6.2, 7.5), (6.1, 18.8), (9.4, 18.8), (9.4, 21.0),
           (6.2, 20.9), (6.2, 21.9), (9.9, 21.8), (9.8, 23.9), (11.8, 23.9), (11.7, 29.3), (13.6, 29.3), (13.5, 37.8),
           (13.3, 42.7), (2.6, 45.6), (-1.3, 46.1), (-6.5, 47.3), (-10.7, 48.4), (-10.8, 22.0), (-4.7, 21.9),
           (-4.7, 18.9), (-11.0, 18.9), (-11.1, 12.7), (-11.0, 7.3), (-11.5, 7.3), (-11.5, -8.4)]


def draw(h):
    s = h.site(9.9)
    part = h.part
    p = []
    # The old ice house: white walls to the cornice and a hipped roof, its ridge running north-south.
    p.append(part(s.ring([(-11.5, -8.5), (11.2, -8.5), (11.3, 7.5), (-11.5, 7.5)]), 0, 13.5, 4.5, 'hipped'))
    # Its three round-arched gables on the west front, each a short barrel running back into the roof.
    for c in (-6.9, -0.15, 6.6):
        p.append(part(s.box(c - 2.3, c + 2.3, -8.5, -2.0), 8.0, 11.5, 2.3, 'round'))
    # One more on the north side, at its east end.
    p.append(part(s.box(4.6, 11.2, 2.7, 7.3), 8.0, 11.5, 2.3, 'round'))
    # The extension. A link on the north side, with the round stair, where the outline steps back.
    p.append(part(s.box(6.2, 9.5, 7.5, 21.8), 0, 7.0))
    p.append(part(s.circle(8.3, 11.4, 1.2, 16), 0, 9.0))
    # The top-lit hall behind the old house, with three north-south skylights.
    p.append(part(s.box(-11.0, 6.2, 7.5, 18.9), 0, 10.0))
    for o in (9.8, 13.2, 16.6):
        p.append(part(s.box(-9.8, 5.0, o - 1.2, o + 1.2), 10.0, 11.0, 1.0, 'gabled'))
    # Four barrel vaults running east, the southern one starting behind the recess on the south side.
    for a0, a1, o0 in ((-10.7, -5.2, 21.9), (-5.2, 0.3, 18.9), (0.3, 5.8, 18.9), (5.8, 11.3, 21.9)):
        p.append(part(s.box(a0, a1, o0, 34.0), 0, 12.0, 2.5, 'round'))
    # The flat-roofed block at the back, to the mapped east wall.
    p.append(part(s.ring([(-10.7, 34.0), (13.5, 34.0), (13.5, 37.8), (13.3, 42.7), (2.6, 45.6), (-1.3, 46.1),
                          (-6.5, 47.3), (-10.7, 48.4)]), 0, 12.5))
    # Its mark: the west front, three arched gables with their high windows over the plain wall.
    mark = ['.#...#...#.',
            '###.###.###',
            '#.###.###.#',
            '#.###.###.#',
            '###########',
            '###########',
            '###########']
    # Seen from across the pond: the camera looks east-south-east at the west front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 100, 'g': mark}
