"""Victoria and Albert Museum, Cromwell Road, South Kensington, London (Francis Fowke, Godfrey Sykes and others, 1856 to
1873, around the garden quadrangle; Science Schools, now the Henry Cole Wing, Henry Scott, 1867 to 1871; Cast Courts,
Henry Scott, 1873; Cromwell Road and Exhibition Road fronts, Aston Webb, 1899 to 1909; Exhibition Road Courtyard,
AL_A, 2017).

The outline is OpenStreetMap's (relation 29795, Victoria and Albert Museum, fetched for this drawing): the whole block
between Exhibition Road and the Holy Trinity grounds, with the John Madejski Garden as its courtyard and the open
Exhibition Road Courtyard cut out at the west. OpenStreetMap gives it one height (4 levels), so the volumes are drawn
here from an aerial photograph (Esri World Imagery) laid over the outline, and from photographs of the Cromwell Road
front, the tower, and the domed corner at Exhibition Road (Wikimedia Commons).

Published: the Cromwell Road front is 720 ft (220 m) long, four gallery levels, with the tower at its centre carrying
an open-work crown and a figure of Fame; the Cast Courts are two skylit halls with ceilings 83 ft (25 m) high; the
Henry Cole Wing has five storeys. Estimated: the front's parapet (23 m, from the storeys), the tower (frontispiece to
30 m, square stage to 38 m, octagonal colonnaded stages to 47 m, crown to 52 m, Fame to 55 m, measured against the front
in a photograph of about 1914), the corner domes, the Fashion Gallery's octagon (about 38 m across, from the aerial),
the north galleries and the lecture-theatre block, and the general height of the older ranges (18 m).

`along` runs east-north-east with the Cromwell Road front (bearing 75), from the pin; `out` runs south-south-east, towards
Cromwell Road. The front stands at out = 68 to 73, from along = -150 (Exhibition Road) to 68; the tower at along = -41.
"""

OUTER = [(-133.0, -54.9), (-132.4, -54.7), (-132.5, -53.4), (-131.5, -53.3), (-103.2, -49.3), (-103.8, -42.5),
         (-92.3, -45.6), (-93.2, -33.0), (-94.4, -16.0), (-136.4, -16.5), (-137.4, -16.7), (-139.4, -2.2),
         (-150.3, 68.4), (-137.2, 70.2), (-137.0, 69.3), (-105.2, 72.5), (-105.1, 73.1), (-91.0, 73.4), (-90.8, 69.6),
         (-88.9, 68.7), (-88.9, 67.5), (-61.8, 68.1), (-61.8, 69.2), (-39.2, 69.0), (-19.6, 69.1), (9.0, 67.5),
         (9.5, 70.8), (23.6, 69.0), (23.6, 67.8), (68.5, 62.4), (67.3, 50.0), (65.5, 48.6), (61.5, 49.0), (60.3, 41.9),
         (71.6, 40.2), (74.8, 39.5), (73.4, 30.4), (70.0, 30.7), (65.6, 31.3), (43.7, -98.8), (39.6, -98.2),
         (38.9, -104.5), (29.1, -102.9), (28.7, -106.1), (22.1, -105.0), (21.3, -109.2), (-5.3, -112.0),
         (-22.2, -110.6), (-32.2, -110.1), (-88.2, -108.3), (-88.6, -104.1), (-89.0, -99.3), (-90.2, -83.5),
         (-102.1, -84.8), (-100.0, -100.8), (-99.7, -103.4), (-99.4, -105.6), (-99.2, -107.2), (-104.0, -107.8),
         (-110.2, -108.6), (-123.1, -110.2), (-123.6, -106.4), (-123.9, -103.7), (-126.2, -104.0), (-127.3, -94.8),
         (-126.5, -94.7), (-130.5, -63.5), (-131.9, -63.7)]
GARDEN = [(-75.8, -59.9), (-61.7, -60.0), (-61.1, -58.1), (-44.7, -57.2), (-26.7, -57.7), (-26.8, -61.2), (-14.1, -61.9),
          (-8.0, -18.6), (-37.4, -17.5), (-37.4, -19.2), (-42.6, -18.9), (-48.3, -18.8), (-48.3, -17.4), (-78.1, -16.4)]


def draw(h):
    s = h.site(75)
    P = h.part
    outer, garden = s.ring(OUTER), s.ring(GARDEN)
    p = []
    # The older ranges and galleries round the garden, at one general height.
    p.append([[outer, garden], 0, 18.0, 0, 'flat', None, 0])
    # Aston Webb's Cromwell Road range, following the mapped front.
    front = s.ring([(-150.3, 68.4), (-137.2, 70.2), (-105.2, 72.5), (-91.0, 73.4), (-88.9, 68.0), (-61.8, 68.5),
                    (-39.2, 69.0), (-19.6, 69.1), (9.0, 67.5), (23.6, 69.0), (68.5, 62.4), (67.3, 50.0),
                    (-148.6, 52.0)])
    p.append(P(front, 0, 23.0, 2.0, 'hipped'))
    # Its Exhibition Road range, north to the courtyard.
    p.append(P(s.ring([(-148.6, 52.0), (-134.0, 52.0), (-123.0, -16.5), (-137.4, -16.7)]), 0, 22.0, 2.0, 'hipped'))
    # The colonnaded screen across the Exhibition Road Courtyard.
    p.append(P(s.ring([(-139.4, -16.6), (-137.6, -16.6), (-131.4, -54.4), (-133.2, -54.4)]), 0, 9.0))
    # Domed pavilions: at the Exhibition Road corner, at the north end of that range, at the east end of the front.
    for a, o, r, eave, top in ((-140.0, 58.0, 7.5, 29.0, 37.0), (-131.0, -10.0, 5.0, 24.0, 30.0),
                               (62.0, 55.0, 5.5, 25.0, 32.0)):
        p.append(P(s.circle(a, o, r, 16), 0, eave))
        p.append(P(s.circle(a, o, r, 16), eave, top, top - eave, 'dome'))
        p.append(P(s.circle(a, o, 1.2, 8), top, top + 3.0, 2.0, 'cone'))
    # The pavilions in the front either side of the tower.
    for a in (-98.0, 16.5):
        p.append(P(s.box(a - 7, a + 7, 55.0, 72.0), 0, 26.0, 4.0, 'hipped'))
    # The tower: the frontispiece with the entrance arch, a square stage, two octagonal colonnaded stages, the crown, Fame.
    p.append(P(s.box(-50.0, -32.0, 52.0, 72.5), 0, 30.0, 4.0, 'gabled'))
    p.append(P(s.box(-49.0, -33.0, 53.0, 69.0), 0, 38.0))
    p.append(P(s.circle(-41.0, 61.0, 7.0, 8), 38.0, 43.0))
    p.append(P(s.circle(-41.0, 61.0, 6.2, 8), 43.0, 47.0))
    p.append(P(s.circle(-41.0, 61.0, 5.0, 8), 47.0, 52.0, 4.5, 'dome'))
    p.append(P(s.circle(-41.0, 61.0, 0.9, 6), 52.0, 55.0, 2.0, 'cone'))
    # The entrance rotunda behind the tower.
    p.append(P(s.circle(-41.0, 42.0, 8.0, 16), 0, 24.0, 5.0, 'dome'))
    # Webb's octagonal Fashion Gallery, glazed roof.
    p.append(P(s.circle(-103.0, 14.0, 19.0, 8), 0, 24.0, 7.0, 'pyramidal'))
    # The Cast Courts: two skylit halls, their ridges running north-north-west.
    p.append(P(s.box(7.0, 31.0, -27.0, 31.0), 0, 30.0, 6.0, 'gabled'))
    p.append(P(s.box(31.0, 55.0, -25.0, 32.0), 0, 30.0, 6.0, 'gabled'))
    # The north galleries under glass east of the garden.
    p.append(P(s.ring([(-8.0, -30.0), (50.0, -30.0), (40.0, -98.0), (-5.0, -102.0)]), 0, 22.0, 4.0, 'hipped'))
    # The lecture-theatre block on the north side of the garden, with its small dome.
    p.append(P(s.box(-62.0, -26.0, -88.0, -62.0), 0, 25.0, 5.0, 'hipped'))
    p.append(P(s.circle(-44.0, -86.0, 3.5, 12), 22.0, 29.0, 4.0, 'dome'))
    # The Henry Cole Wing, five storeys, at the north-west.
    p.append(P(s.ring([(-130.5, -63.5), (-127.3, -94.8), (-123.1, -110.2), (-100.0, -107.5), (-102.1, -84.8),
                       (-103.0, -55.0)]), 0, 27.0, 3.0, 'hipped'))
    # Its mark: the tower over the front.
    mark = ['.....#.....',
            '....###....',
            '...#.#.#...',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '..#######..',
            '#####.#####',
            '###..#..###',
            '###.###.###',
            '###########']
    # Seen from Cromwell Road, looking north-north-west at the front and the tower.
    return {'o': [outer, garden], 'p': p, 'v': 345, 'g': mark}
