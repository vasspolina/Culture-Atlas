"""King Abdulaziz Center for World Culture (Ithra), Dhahran (Snøhetta; competition 2007, built 2008-2016, opened 2017-18).

A cluster of rounded "pebbles" clad in stainless-steel tubes, set in a sunken landscape: the Knowledge Tower, the low
library pebble (over the Great Hall), the Keystone that leans between the two, and a separate low pebble to the
northeast. The museum, Great Hall, cinema and archive lie mostly below grade and are not drawn.

Sources: the five footprints OpenStreetMap maps for the centre (ways 711880050-711880054, all named Ithra, Q28155053),
which match satellite imagery closely and are used as they are; satellite imagery for which pebble is which (the tower
is the northwest one, the library the large south one with the oculus); four Commons photographs ("King Abdulaziz
Center for World Culture.jpg", "... 2.jpg", "... facade.jpg", "Ithra Building.png"), seen from the east and
southeast; the tower's height and 18 floors as published (90 m; Snøhetta gives about 110 m, likely to a higher point
or including the plaza drop). Estimated from the photographs: the tower's plan (0.78 of the mapped outline, which looks traced
from the tower's top in oblique imagery), its slight swelling with height and its
rounded crown from about 76 m; the library pebble about 26 m, the northeast pebble about 15 m, the Keystone lifted
from about 9 m to about 34 m.

Coordinates are metres east and north of the pin (no rotated frame: the pebbles follow no street).
"""

# The OpenStreetMap footprints, metres east/north of the pin.
TOWER = [(-89.9, -18.4), (-97.5, -17.1), (-104.3, -13.6), (-108.4, -11.0), (-112.6, -7.4), (-116.4, -3.6), (-117.9, 0.7),
         (-117.0, 7.0), (-112.8, 16.1), (-105.4, 27.4), (-93.7, 43.7), (-89.3, 45.8), (-85.4, 46.3), (-78.4, 43.3),
         (-69.1, 37.6), (-61.1, 32.1), (-56.8, 28.0), (-54.9, 23.2), (-55.5, 18.1), (-61.5, 10.8), (-79.4, -10.9),
         (-82.1, -14.2), (-86.1, -17.6)]
LIBRARY = [(-78.0, -68.3), (-47.9, -92.9), (-42.8, -93.5), (-36.7, -88.4), (-19.9, -66.4), (-4.9, -41.3), (0.7, -25.9),
           (0.9, -15.0), (-3.0, -7.6), (-9.5, -1.4), (-16.7, 2.2), (-24.2, 2.6), (-32.0, -4.4), (-46.1, -13.0),
           (-52.1, -16.7), (-63.8, -29.9), (-77.0, -49.6), (-80.4, -57.7), (-80.8, -63.4)]
NORTHEAST = [(-20.9, 27.5), (-10.8, 74.2), (-7.8, 78.6), (-0.0, 79.5), (9.4, 77.3), (21.0, 72.1), (28.3, 68.4),
             (30.6, 65.1), (29.7, 59.5), (14.3, 27.1), (4.9, 12.2), (1.9, 17.5), (-5.9, 18.0), (-10.8, 19.7),
             (-15.6, 21.1), (-18.6, 23.1)]
KEYSTONE = [(-71.0, -18.9), (-57.3, -5.4), (-46.1, -13.0), (-32.0, -4.4), (-24.2, 2.6), (-22.7, 5.3), (-22.7, 8.5),
            (-25.6, 10.8), (-30.9, 12.8), (-35.8, 14.4), (-47.7, 4.1), (-47.9, 17.9), (-52.6, 17.0), (-61.5, 10.8),
            (-79.4, -10.9)]


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts, f=1.0, shift=(0.0, 0.0)):
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        r = [[round(s.lon + (cx + (e - cx) * f + shift[0]) / s.k, 6), round(s.lat + (cy + (n - cy) * f + shift[1]) / 111320, 6)]
             for e, n in pts]
        return r + [r[0]]

    p = []
    # The Knowledge Tower: slightly narrower at the foot, swelling to its full plan, then a rounded crown to 90 m.
    # OpenStreetMap's outline is the tower's top as traced off oblique imagery; the photographs give a shaft about
    # 45 m across, so the plan is drawn at 0.78 of it about its middle.
    for base, top, f in ((0, 20, 0.68), (20, 40, 0.72), (40, 60, 0.76), (60, 76, 0.78)):
        p.append(part(ring(TOWER, f), base, top))
    for base, top, f in ((76, 82, 0.74), (82, 86.5, 0.66), (86.5, 89, 0.53), (89, 90, 0.35)):
        p.append(part(ring(TOWER, f), base, top))
    # The library pebble: a low rounded mound, stepped in to about 26 m.
    for base, top, f in ((0, 8, 1.0), (8, 15, 0.97), (15, 20, 0.9), (20, 23.5, 0.78), (23.5, 26, 0.58)):
        p.append(part(ring(LIBRARY, f), base, top))
    # The northeast pebble, lower, to about 15 m.
    for base, top, f in ((0, 6, 1.0), (6, 11, 0.95), (11, 13.5, 0.84), (13.5, 15, 0.62)):
        p.append(part(ring(NORTHEAST, f), base, top))
    # The Keystone: held up between tower and library, its underside lifted off the plaza, rounded on top.
    for base, top, f in ((9, 14, 0.8), (14, 28, 1.0), (28, 32, 0.88), (32, 34, 0.64)):
        p.append(part(ring(KEYSTONE, f), base, top))
    # Its foot, where it comes down by the tower.
    p.append(part(ring([(-79.4, -10.9), (-71.0, -18.9), (-61.0, -9.0), (-66.0, 2.0)]), 0, 9))
    o = [ring(TOWER, 0.78), ring(LIBRARY), ring(NORTHEAST), ring(KEYSTONE)]
    # Its mark: the tall rounded tower rising behind the low pebbles.
    mark = ['....###....',
            '...#####...',
            '...#####...',
            '...#####...',
            '...#####...',
            '...#####...',
            '...######..',
            '.#########.',
            '###########',
            '###########']
    # Seen from the east, as in the photographs: the library pebble on the left, the Keystone and tower behind.
    return {'o': o, 'p': p, 'v': 265, 'g': mark}
