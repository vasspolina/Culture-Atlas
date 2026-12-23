"""Phoenix Art Museum, 1625 N Central Avenue, Phoenix (Alden B. Dow with Blaine Drake, 1959; enlarged 1965;
Tod Williams Billie Tsien, 1996 and 2006).

The complex fills the block at the north-east corner of Central Avenue and McDowell Road. OpenStreetMap maps it as one
multipolygon (relation 2048105) with no heights. Its outer ring matches the ESRI aerial within a metre or two and is
kept here as the outline, copied in metres from the pin. The volumes are split from that aerial: the long gallery
ranges along Central Avenue on the west, a low 1950s and 1960s range on the north and south of the central garden
court, the 2006 entry pavilion with its flat cantilevered canopy at the north-west corner facing the entry court and
parking, and the eastern blocks. Photographs used: Wikimedia Commons views of the north entrance and canopy across the
entry lawn, the Katz Wing seen from the lobby, the corner box on Central Avenue by night, and the garden.

Published: the 2006 gallery wing (Katz Wing) has four gallery levels under a 45 ft (13.7 m) skylight; the entry
pavilion has 15 ft (4.6 m) glass and a 40 ft (12 m) cantilevered canopy; the 1996 phase added 50,000 sq ft. Every
height here is an estimate from the photographs: Katz Wing 18 m, the 1996 galleries on Central Avenue 14 m, the
lobby 5.5 m under a canopy to 6.5 m, the older ranges 7 to 10 m, the raised gallery and Great Hall roofs 12 to 14 m.
Not established: which eastern blocks belong to the Phoenix Theatre, which shares the complex (100 E McDowell Road);
they are drawn because they are one joined building with the museum.

`along` runs north, `out` runs east, in metres from the record's pin, which lies on the eastern block.
"""

# OpenStreetMap's outer ring (way 151494786) in metres east, north of the pin.
RING = [(-80.3, 57.7), (-42.0, 57.7), (-42.0, 60.0), (-9.8, 60.0), (-9.8, 57.6), (14.9, 57.6), (14.9, 56.0),
        (30.5, 56.0), (30.5, 45.1), (27.9, 45.1), (27.9, 19.3), (16.0, 19.3), (16.0, -5.2), (19.8, -5.2),
        (19.8, -14.3), (-16.0, -14.3), (-16.0, 12.1), (-79.3, 12.1), (-79.3, 4.2), (-97.0, 4.2), (-97.0, -4.1),
        (-101.5, -4.1), (-101.5, -12.2), (-108.3, -12.2), (-108.3, -38.4), (-93.1, -38.4), (-93.1, -36.0),
        (-61.8, -36.0), (-61.8, -32.5), (-54.7, -32.5), (-54.7, -34.9), (-47.6, -34.9), (-47.6, -23.2),
        (-18.0, -23.2), (-18.0, -16.0), (1.3, -16.0), (1.3, -23.2), (16.9, -23.2), (16.9, -64.2), (-48.3, -64.2),
        (-48.3, -57.0), (-55.2, -57.0), (-55.1, -78.5), (-65.6, -78.5), (-65.6, -74.1), (-89.8, -74.1),
        (-89.8, -67.1), (-115.3, -67.1), (-115.3, -82.0), (-131.5, -82.0), (-131.5, -8.5), (-126.5, -8.5),
        (-126.5, 13.8), (-131.0, 13.8), (-131.0, 61.1), (-137.6, 61.1), (-137.6, 89.3), (-107.0, 89.3),
        (-107.0, 73.6), (-94.6, 73.6), (-94.6, 50.5), (-80.3, 50.5)]


def draw(h):
    s = h.site(0)
    part = h.part
    p = []

    def box(e0, e1, n0, n1, top, base=0.0):
        p.append(part(s.box(n0, n1, e0, e1), base, top))

    # North-west: the 2006 entry pavilion, glass under a thin flat canopy, and the taller lobby box behind it.
    box(-134.0, -110.0, 61.1, 80.0, 5.5)
    box(-137.6, -107.0, 61.1, 89.3, 6.5, 5.5)
    box(-131.0, -114.0, 59.0, 78.0, 9.0)
    # West, along Central Avenue: the Katz Wing (2006), four gallery levels.
    box(-131.0, -114.0, 13.8, 58.0, 18.0)
    box(-114.0, -107.0, 4.2, 61.1, 8.0)
    box(-107.0, -94.6, 50.5, 73.6, 8.0)
    # West, south of the light well: the 1996 galleries and Whitman Hall, to the McDowell corner.
    box(-131.5, -115.3, -82.0, -12.0, 14.0)
    box(-126.5, -115.3, -12.0, 13.8, 7.0)
    box(-115.3, -101.5, -12.2, 4.2, 7.0)
    box(-115.3, -108.3, -38.4, -12.2, 7.0)
    # North range, on the garden court: the long low roof, with the Great Hall and two gallery roofs above it.
    box(-94.6, 16.0, 12.1, 57.6, 8.0)
    box(-80.3, -42.0, 50.5, 57.7, 8.0)
    box(-42.0, -9.8, 57.6, 60.0, 8.0)
    box(-97.0, -79.3, 4.2, 12.1, 8.0)
    box(-73.6, -40.0, 12.1, 31.0, 12.0)
    box(-22.0, -4.7, 18.0, 38.0, 12.0)
    box(-4.7, 6.9, 17.0, 40.0, 14.0)
    box(14.9, 30.5, 45.1, 56.0, 10.0)
    box(16.0, 27.9, 19.3, 45.1, 10.0)
    # East: the block the pin stands on.
    box(-16.0, 16.0, -14.3, 12.1, 10.0)
    box(16.0, 19.8, -14.3, -5.2, 10.0)
    # South range: the low block west of the court's south side, the white block with its raised roof, and the
    # dark-roofed block reaching east to the service drive.
    box(-115.3, -93.1, -67.1, -38.4, 8.0)
    box(-93.1, -89.8, -67.1, -36.0, 8.0)
    box(-89.8, -55.1, -74.1, -36.0, 9.0)
    box(-88.0, -77.0, -60.0, -48.0, 12.0)
    box(-65.6, -55.1, -78.5, -74.1, 9.0)
    box(-55.1, -47.6, -57.0, -32.5, 8.0)
    box(-48.3, 16.9, -64.2, -23.2, 10.0)
    box(-18.0, 1.3, -23.2, -16.0, 8.0)

    o = [s.at(n, e) for e, n in RING]
    # The north entrance canopy over the glass lobby, the Katz Wing standing behind.
    mark = ['...........',
            '..######...',
            '..######...',
            '..######...',
            '..######...',
            '###########',
            '...........',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    return {'o': [o + [o[0]]], 'p': p, 'v': 135, 'g': mark}
