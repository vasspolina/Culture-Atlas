"""Meridian Hall, Toronto (formerly the O'Keefe Centre, Hummingbird Centre and Sony Centre; Earle C. Morgan and Peter
Dickinson, 1960; restored 2008 to 2010, when the L Tower was built on the southwest corner of the site).

OpenStreetMap outlines the hall well (way 42334918) and splits it into the parts the building is made of: a foyer strip
on Front Street, a fan-shaped auditorium, the ring of lower building around it and the stage house at the south end, but
gives them heights only by storey count, and its file also caught three slices of the 200 m L Tower next door. Here the
mapped outline and the mapped corners are kept; the L Tower is left out. Sources: Wikipedia (architects, dates, the
three forms of entrance block, auditorium and fly tower); photographs on Wikimedia Commons from the northwest corner of
Front and Yonge (2008), from Yonge Street looking east (2025), and under the canopy (1960, 2017); Esri aerial imagery,
whose roof shapes and shadows match the mapped fan and show the stage house as the tallest part, the auditorium next
and the limestone block lowest.

No height is published; all are estimates from the photographs and the shadows: the limestone block 14 m, the
copper-clad auditorium roof 25 m at its back (north) wall falling in steps to 19 m at the proscenium, as seen along
Yonge Street, the stone stage house 28 m (mapped at nine storeys), the cantilevered canopy over the Front Street drive
at about 5.5 m. The canopy's size and skew (it follows Front Street East, which bends off the grid here) are from the
aerial view, about 27 m by 19 m.

`along` runs east along the street grid (bearing 73), from the hall's northwest corner on Front Street; `out` runs
south, toward the stage and The Esplanade. Yonge Street is at along = -18.
"""


def draw(h):
    s = h.site(73, 43.6469463, -79.3763574)
    part = h.part
    pts = [(0.0, 0.0), (-10.4, 3.5), (-10.4, 9.3), (-17.4, 8.5), (-18.1, 53.1), (-17.9, 65.2), (-4.3, 65.1),
           (-5.0, 85.8), (29.7, 84.7), (30.0, 82.9), (44.5, 82.7), (44.4, 8.4), (37.7, 9.5), (37.0, -10.5),
           (23.6, -6.6)]
    outline = [s.ring(pts)]
    p = []
    # The limestone block: the foyer on Front Street and the ring around the auditorium, on its glazed ground floor.
    p.append(part(s.ring([(-10.4, 9.3), (1.2, 10.1), (15.9, 10.7), (28.7, 10.3), (37.7, 9.5), (44.4, 8.4),
                          (44.4, 65.3), (-4.3, 65.1), (-17.9, 65.2), (-18.1, 53.1), (-17.4, 8.5)]), 0, 14.0))
    # The glazed foyer front under the canopy.
    p.append(part(s.ring([(-10.4, 3.5), (0.0, 0.0), (23.6, -6.6), (37.0, -10.5), (37.7, 9.5), (-10.4, 9.3)]), 0, 4.5))
    # The canopy over the drive, cantilevered, skewed to Front Street East.
    p.append(part(s.ring([(-5.3, -7.3), (20.5, -14.1), (25.1, 4.2), (-1.8, 10.7)]), 5.2, 6.2))

    # The fan-shaped auditorium, wide at its back wall on the foyer side and narrow at the stage; its copper roof
    # falls toward the stage, drawn in slices.
    def fan(o):
        t = (o - 23.4) / (65.4 - 23.4)
        return -14.0 + (0.6 + 14.0) * t, 42.7 + (28.5 - 42.7) * t
    steps = [(21.0, 24.0, 23.5), (24.0, 34.0, 25.0), (34.0, 45.0, 23.5), (45.0, 55.0, 21.5), (55.0, 65.3, 19.5)]
    for o0, o1, top in steps:
        w0, e0 = fan(o0)
        w1, e1 = fan(o1)
        p.append(part(s.ring([(w0, o0), (e0, o0), (e1, o1), (w1, o1)]), 14.0, top))
    # The stone stage house across the south end, the tallest part.
    p.append(part(s.ring([(-4.3, 65.1), (44.4, 65.3), (44.5, 82.7), (30.0, 82.9), (29.7, 84.7), (-5.0, 85.8)]), 0, 28.0))

    # Its mark: the long limestone block, the copper auditorium rising behind it and the stage house at the right.
    mark = ['...##......',
            '...#####.##',
            '...########',
            '###########',
            '###########',
            '###########',
            '.#.#.#.#.#.']
    # Seen from the northwest corner of Front and Yonge, looking southeast across the canopy and the Yonge front.
    return {'o': outline, 'p': p, 'v': 140, 'g': mark}
