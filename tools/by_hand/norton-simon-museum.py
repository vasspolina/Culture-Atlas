"""Norton Simon Museum, 411 West Colorado Boulevard, Pasadena (built as the Pasadena Art Museum by Thornton Ladd and
John Kelsey of Ladd & Kelsey, 1969; galleries remodelled by Frank Gehry, 1995 to 1999; theater by Gensler).

A low building on a white base, its curving walls faced with Edith Heath's 115,000 brown glazed tiles: a central hall
round a spiral stair, from which arms run west (17th and 18th century galleries, ending in a rounded pavilion), east
(14th to 16th century), north (the theater) and south-west and south-east along Colorado Boulevard (20th and 19th
century galleries), each arm ending in a tall pavilion with rounded corners. The entrance is a low glazed front on the
east side, at the end of the forecourt with Rodin's Burghers of Calais; the sculpture garden and its pond lie west, in
the angle between the west and south-west arms (garden not drawn).

Sources: the museum's visitor plan of the main level, aerial imagery (Esri World Imagery) for the roofs, which show a
round drum on each big pavilion and over the hall, square roof lights and the theater's raised box; and photographs
(ArchEyes, 2020) of the south-west pavilion from Colorado Boulevard and of the entrance from the forecourt.
Published: the tiles, the architects and dates. Plan positions: OpenStreetMap's outline (way 558328380, which agrees
with the imagery), simplified to half a metre, and the roof features read from the imagery. Estimated: every height.
The south-west pavilion's width (22 m) scales the Colorado Boulevard photograph: tile walls about 9.5 m, a set-back
tier to 10.5 m and a drum about 9 m across to 11.6 m; the arms and hall about 5.5 m (the entrance photograph shows
the hall's roof low behind the glazed front, with its raised block and drum above it).

`along` runs east, `out` runs south, from the pin, which stands in the central hall (on the building). Colorado
Boulevard is at out = 70.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part

    def pt(x, y):          # metres east and north of the pin
        return (x, -y)

    def rr(x0, x1, y0, y1, r, n=5):
        """A rounded rectangle, east x0..x1, north y0..y1, corner radius r."""
        pts = []
        for cx, cy, a0 in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)):
            for i in range(n + 1):
                a = math.radians(a0 + 90 * i / n)
                pts.append(pt(cx + r * math.cos(a), cy + r * math.sin(a)))
        return s.ring(pts)

    def disc(x, y, r):
        return s.circle(x, -y, r, 24)

    outline = [
        (-7.5, -40.0), (-24.4, -40.1), (-26.3, -42.7), (-28.1, -42.3), (-28.6, -41.1), (-30.6, -48.2), (-39.4, -48.6), (-46.8, -48.4),
        (-47.6, -47.5), (-48.5, -44.1), (-50.9, -44.6), (-52.8, -42.1), (-57.5, -40.5), (-57.1, -33.6), (-53.2, -32.8), (-51.0, -30.0),
        (-49.2, -30.4), (-48.8, -31.4), (-47.7, -27.0), (-46.7, -26.1), (-31.7, -26.0), (-30.0, -26.8), (-28.5, -33.3), (-28.1, -32.2),
        (-26.4, -31.9), (-25.6, -32.7), (-25.6, -30.8), (-25.3, -33.4), (-24.4, -34.3), (-11.6, -34.0), (-9.2, -23.7), (-9.9, -22.3),
        (-12.3, -21.6), (-12.8, -23.6), (-15.3, -23.1), (-15.4, -9.1), (-12.6, -8.5), (-12.2, -10.4), (-9.6, -8.7), (-11.1, -0.4),
        (-12.5, 1.9), (-22.3, 1.8), (-23.3, 1.2), (-24.1, -0.8), (-24.6, 1.5), (-24.9, 0.7), (-26.8, 0.7), (-27.1, 2.1),
        (-27.6, 0.7), (-29.5, 0.7), (-29.8, 2.1), (-30.3, 0.7), (-32.2, 0.7), (-32.6, 2.0), (-33.2, 0.7), (-35.1, 0.7),
        (-35.6, 2.0), (-56.9, 1.9), (-57.8, -4.0), (-59.7, -6.4), (-68.6, -6.5), (-70.5, -5.3), (-72.1, 1.9), (-76.3, 2.7),
        (-72.3, 3.9), (-72.2, 6.5), (-76.0, 6.8), (-76.0, 7.3), (-72.2, 8.0), (-70.4, 15.6), (-68.8, 16.7), (-59.7, 16.7),
        (-58.4, 15.5), (-57.3, 10.5), (-56.6, 11.5), (-54.5, 11.5), (-53.8, 10.5), (-53.4, 11.6), (-51.3, 11.6), (-50.9, 10.5),
        (-50.5, 11.6), (-48.4, 11.6), (-47.9, 10.6), (-47.5, 11.6), (-45.4, 11.6), (-44.3, 10.6), (-43.2, 13.6), (-20.7, 13.7),
        (-21.5, 14.9), (-21.1, 17.1), (-20.0, 17.3), (-20.9, 17.9), (-20.5, 19.7), (-19.4, 20.0), (-19.1, 21.1), (-17.0, 21.1),
        (-16.5, 20.0), (-16.2, 21.1), (-14.1, 21.1), (-13.2, 20.1), (-13.3, 30.6), (-12.7, 31.6), (-10.4, 32.2), (-10.4, 35.7),
        (-12.9, 36.4), (-13.3, 37.2), (-13.0, 43.8), (-6.1, 45.8), (-4.8, 46.9), (-4.6, 49.0), (-3.9, 47.0), (-2.7, 46.2),
        (2.8, 46.4), (4.1, 49.0), (5.3, 45.9), (13.1, 43.5), (13.1, 37.7), (12.3, 36.4), (9.9, 35.9), (9.9, 32.3),
        (12.9, 31.1), (13.2, 20.2), (13.9, 21.3), (16.0, 21.3), (16.5, 20.2), (16.8, 21.3), (18.9, 21.3), (19.3, 20.3),
        (20.4, 20.3), (20.9, 18.3), (19.9, 17.5), (21.1, 17.4), (21.5, 15.4), (20.6, 14.6), (21.7, 10.9), (24.4, 10.6),
        (25.2, 12.7), (25.7, 11.7), (25.2, 10.6), (26.2, 11.5), (28.1, 11.0), (28.3, 10.0), (29.9, 15.0), (40.8, 15.3),
        (42.0, 14.5), (42.8, 10.6), (43.1, 11.6), (44.6, 12.0), (45.2, 11.1), (44.6, 13.1), (45.1, 13.2), (45.8, 10.9),
        (50.6, 8.8), (50.5, 1.6), (46.5, 0.6), (44.6, -1.2), (43.1, -1.0), (42.7, -0.1), (41.3, -4.5), (29.8, -4.4),
        (28.4, 0.7), (27.9, -0.5), (26.3, -0.8), (25.4, 0.0), (25.3, -1.9), (24.0, 1.9), (12.4, 1.9), (9.8, -8.8),
        (12.0, -10.2), (13.3, -7.7), (15.7, -8.4), (16.0, -22.2), (13.3, -22.9), (11.8, -21.7), (10.0, -22.3), (11.9, -32.6),
        (12.9, -33.3), (25.5, -33.3), (26.4, -32.8), (28.0, -27.1), (28.6, -27.2), (27.5, -30.2), (28.4, -29.5), (30.8, -30.9),
        (32.5, -24.5), (38.6, -24.3), (39.5, -24.8), (40.1, -27.1), (42.3, -28.5), (42.3, -30.1), (41.3, -30.7), (47.4, -30.9),
        (48.5, -34.0), (50.7, -34.4), (48.6, -35.2), (49.5, -35.9), (49.5, -37.7), (48.6, -38.3), (50.6, -38.5), (50.6, -39.1),
        (48.7, -39.4), (47.5, -42.6), (41.3, -42.8), (39.4, -39.3), (36.9, -38.8), (35.0, -45.7), (33.7, -46.8), (24.2, -46.8),
        (23.6, -46.4), (22.4, -40.9), (21.4, -39.9), (6.8, -40.0), (5.8, -41.6), (-5.0, -41.6)]
    base = s.ring([pt(x, y) for x, y in outline])
    p = []
    # The whole plan at the height of the arms and the hall, as OpenStreetMap outlines it.
    p.append(part(base, 0, 5.5))
    # The south-west pavilion (20th century), the one seen from Colorado Boulevard: tile walls, a set-back tier, a drum.
    p.append(part(rr(-48.0, -29.0, -48.5, -26.0, 4.5), 0, 9.5))
    p.append(part(rr(-46.2, -30.8, -46.7, -27.8, 4.0), 9.5, 10.5))
    p.append(part(disc(-39.0, -36.5, 4.5), 10.5, 11.6))
    # The lower annex on its west side.
    p.append(part(rr(-57.4, -48.0, -44.0, -30.5, 2.5), 0, 6.5))
    # The west pavilion (17th and 18th centuries), at the end of the long west arm.
    p.append(part(rr(-72.2, -57.6, -6.5, 16.7, 4.0), 0, 9.5))
    p.append(part(rr(-70.6, -59.2, -4.9, 15.1, 3.5), 9.5, 10.3))
    p.append(part(disc(-65.0, 6.5, 4.3), 10.3, 11.4))
    # The east pavilion (14th to 16th centuries): a tall rounded block with a square roof light, a lower east lobe.
    p.append(part(rr(28.6, 42.6, -4.4, 15.2, 3.5), 0, 9.0))
    p.append(part(s.box(31.6, 37.6, -10.4, -4.4), 9.0, 10.0))
    p.append(part(rr(42.0, 50.5, 0.8, 11.0, 2.0), 0, 6.5))
    p.append(part(disc(45.5, 6.0, 2.2), 6.5, 7.6))
    # The south-east end (19th century): a smaller rounded pavilion and a drum over the gallery beside it.
    p.append(part(rr(38.5, 48.6, -42.7, -24.6, 3.0), 0, 8.0))
    p.append(part(rr(23.0, 36.5, -46.7, -27.5, 3.5), 0, 6.5))
    p.append(part(disc(28.5, -39.0, 3.0), 6.5, 8.0))
    # The theater to the north: a raised box inside a lower rim.
    p.append(part(rr(-11.0, 10.0, 21.5, 46.0, 3.5), 0, 9.5))
    # The central hall: a drum over the spiral stair, a raised block with a drum over the entrance hall, and the square
    # roof light over the big 19th century gallery behind it.
    p.append(part(disc(-1.0, 6.9, 3.7), 5.5, 8.0))
    p.append(part(rr(-10.0, 8.5, -22.0, -7.0, 3.0), 5.5, 7.5))
    p.append(part(disc(-1.0, -14.5, 4.0), 7.5, 9.0))
    p.append(part(s.box(-4.5, 2.5, 26.9, 33.9), 5.5, 6.8))
    mark = ['...####....',
            '.########..',
            '#########..',
            '#########..',
            '#########..',
            '###########',
            '###########',
            '###########']
    # Seen from Colorado Boulevard near Orange Grove, as in the Rose Parade broadcasts: the camera looks north-north-east.
    return {'o': [base], 'p': p, 'v': 15, 'g': mark}
