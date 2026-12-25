"""SCHUNCK in the Glaspaleis, Bongerd 18, Heerlen: the glass fashion house built for Peter Schunck by Frits Peutz
(designed 1933, built May 1934 to May 1935, rijksmonument 1995, restored 1999 to 2003 by Wiel Arets and others).
Now museum, library and music school.

Mapped in OpenStreetMap (way 447877745, "Glaspaleis Schunck", BAG pand 0917100000047751) as one ring with seven
levels and no height. Heights are read from the 3D BAG (LoD 1.3 roof surfaces of that pand, ground 108.0 m NAP):
main glass body 23.8 m, top storey roofs 26.9 to 27.2 m, the roof superstructure ("dakopbouw") at 30.3 m, the white
south-east annex (church side) 20.4 m, stepping down to 8.3 m. Photographs on Wikimedia Commons ("Glaspaleis Heerlen 2025.jpg": the north and west fronts
with the SCHUNCK letters; "Glaspaleis front-west.jpg") show the plain glass box with a set-back glass top storey;
"Glaspaleis back.jpg" shows the white stepped annex at the back; an RCE photograph from a height (20001042) shows the
roof superstructure. Simplified, and so estimated: each roof level as one flat slab; the small round glass stair on
the roof is left out (its place could not be fixed from the photographs), as are the ground-floor
canopy, a 9.6 m strip along the east side and the brick building to the north-east (which the 3D BAG counts in the
same pand, about 20 m).

The frame is north-up: `along` runs north, `out` runs east, origin at the pin, which stands inside the building.
Positions are (north, east) in metres, from the OSM ring and the 3D BAG roof outlines.
"""

def ne(pts):
    """(east, north) pairs as read off the maps, to (along, out) = (north, east)."""
    return [(n, e) for e, n in pts]

# The OSM ring (east, north), with the low south-east corner split off.
BODY = ne([(15.2, -3.8), (14.4, -5.8), (11.2, -8.0), (3.7, -7.3), (1.4, -8.4), (4.4, -14.9), (0.7, -17.1), (-2.4, -18.8),
           (-3.4, -21.0), (-6.2, -15.2), (-7.0, -15.6), (-19.2, 10.0), (-20.7, 13.2), (5.1, 25.3), (7.9, 19.5),
           (12.7, 7.9), (13.6, 3.8)])
STEP = ne([(11.2, -8.0), (6.8, -10.4), (7.0, -13.5), (4.4, -14.9), (1.4, -8.4), (3.7, -7.3)])
LOW = ne([(6.8, -10.4), (8.5, -15.7), (-1.6, -20.2), (-3.4, -21.0), (-2.4, -18.8), (0.7, -17.1), (4.4, -14.9)])
OUTLINE = ne([(15.2, -3.8), (14.4, -5.8), (11.2, -8.0), (6.8, -10.4), (8.5, -15.7), (-1.6, -20.2), (-3.4, -21.0),
              (-6.2, -15.2), (-7.0, -15.6), (-19.2, 10.0), (-20.7, 13.2), (5.1, 25.3), (7.9, 19.5), (12.7, 7.9),
              (13.6, 3.8)])
# The set-back top storey (3D BAG roofs at 26.9 and 27.2 m).
TOP = ne([(13.5, -4.8), (12.4, 1.0), (8.6, 8.1), (5.6, 19.4), (4.2, 24.0), (0.6, 21.4), (-19.6, 13.0),
          (-14.5, 1.4), (-10.2, -7.6), (-8.5, -11.2), (-5.0, -4.9), (-2.7, -9.8), (0.5, -8.8), (10.9, -3.9)])
# The roof superstructure at 30.3 m.
CROWN = ne([(13.5, -4.8), (14.3, -3.2), (12.3, 2.8), (10.7, 6.9), (7.9, 5.4), (0.6, 19.3), (-7.7, 15.3),
            (-16.5, 11.4), (-12.1, 2.5), (-5.8, 5.5), (-4.2, 6.0), (-0.1, -1.6), (-1.2, -2.2), (0.5, -8.8),
            (6.3, -6.1), (10.9, -3.9)])


def draw(h):
    s = h.site(0)
    part = h.part
    p = [
        part(s.ring(BODY), 0, 23.8),
        part(s.ring(STEP), 0, 20.4),
        part(s.ring(LOW), 0, 8.3),
        part(s.ring(TOP), 23.8, 27.0),
        part(s.ring(CROWN), 27.0, 30.3),
    ]
    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 135,
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '###########',
        ],
    }
