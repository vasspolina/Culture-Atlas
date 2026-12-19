"""Miho Museum, Shigaraki, Koka (I. M. Pei, 1997): the museum building on the hilltop, not the reception pavilion.

The pin sits on the museum building itself, the one OpenStreetMap maps as "Miho Museum" (way 390944638), across the
tunnel and the bridge from the reception pavilion. About three quarters of its 17,400 m2 lie under the hill (published);
what stands above it are glass-and-steel roofs on limestone walls. From Esri satellite imagery at 0.25 m a pixel, read
against that outline, and photographs on Wikimedia Commons (the entrance up the stairs from the forecourt, "241119 MIHO
MUSEUM Koga Shiga pref Japan" 07 and 10, "Miho museum" series; the lobby, south corridor and cafe from inside): from
north to south, the North Wing (a hipped glass roof between two paved terraces, set square to the north-east), a narrow
covered link, the entrance hall with its glazed corridors, then the South Wing (a rock-garden court, a gallery strip and
the Pine View cafe under another hipped glass roof, with terraces at the south end).

The entrance roof is an irimoya in glass: a low hipped skirt and above it a steep gabled top whose ridge runs north to
south, so from the forecourt it reads as a trapezoid on a trapezoid. All heights are estimates from the photographs: the
stairs rise about 4.5 m from the forecourt to the hall, the hall's glass walls about 5.5 m to the eaves, the ridge about
12 m above the hall floor (16.5 m above the forecourt). Plan positions are OpenStreetMap's outline (which agrees with the
imagery to a few metres); the roofs' sizes are read from the imagery.

Three frames: `s` at the pin with `along` north and `out` east (the hall, its corridors and the stairs, which run east to
the forecourt); `nw` along 41 degrees for the North Wing (`along` north-east, `out` south-east); `sw` along 142 degrees
for the South Wing (`along` south-east, `out` south-west).
"""


def draw(h):
    part = h.part
    s = h.site(0)
    nw = h.site(41)
    sw = h.site(142)
    p = []

    # The stairs from the forecourt, in three flights, up to the hall's door at out = 11.
    p.append(part(s.box(-9.0, 3.7, 24.0, 29.8), 0, 1.5))
    p.append(part(s.box(-8.1, 4.5, 19.8, 24.0), 0, 3.0))
    p.append(part(s.box(-4.0, 2.5, 11.0, 19.8), 0, 4.5))

    # The entrance hall: a stone base to the hall floor, glass walls to the eaves, the hipped skirt, the gabled top.
    hall = s.box(-9.0, 7.5, -7.0, 11.0)
    p.append(part(hall, 0, 4.5))
    p.append(part(hall, 4.5, 10.0))
    p.append(part(hall, 10.0, 13.0, 3.0, 'hipped'))
    p.append(part(s.box(-7.0, 5.0, -2.5, 6.5), 12.5, 16.5, 3.3, 'gabled'))

    # The glazed corridors north and south of the hall, lower, under hipped glass.
    north = s.box(7.5, 21.5, -3.3, 6.5)
    p.append(part(north, 0, 7.5))
    p.append(part(north, 7.5, 10.0, 2.5, 'hipped'))
    south = s.ring([(-9.0, 3.7), (-27.0, 2.9), (-26.6, -7.7), (-9.3, -5.6)])
    p.append(part(south, 0, 7.5))
    p.append(part(south, 7.5, 10.0, 2.5, 'hipped'))
    # From the south corridor on to the South Wing, low and flat.
    p.append(part(s.ring([(-27.0, 2.9), (-35.1, 2.5), (-34.9, -19.9), (-26.6, -7.7)]), 0, 5.0))

    # The narrow covered link north to the North Wing.
    p.append(part(s.ring([(21.5, 1.7), (21.5, 7.3), (55.3, 10.6), (56.5, 5.3)]), 0, 4.0))

    # The North Wing: a hipped glass roof over the gallery, paved terraces to either side, square to the north-east.
    nwing = nw.box(44.0, 67.0, -48.0, -33.0)
    p.append(part(nwing, 0, 6.0))
    p.append(part(nwing, 6.0, 10.5, 4.5, 'hipped'))
    p.append(part(nw.box(48.5, 60.0, -33.0, -17.8), 0, 2.5))
    p.append(part(nw.box(49.5, 63.0, -62.0, -48.0), 0, 2.5))

    # The South Wing. The rock-garden court: galleries round an open court.
    for a0, a1, o0, o1 in ((15.5, 30.0, 21.5, 24.5), (15.5, 30.0, 34.5, 37.5), (15.5, 18.5, 24.5, 34.5), (27.0, 30.0, 24.5, 34.5)):
        p.append(part(sw.box(a0, a1, o0, o1), 0, 5.0))
    # The gallery strip with its flat stone roof, and the earth-covered galleries beside it.
    p.append(part(sw.box(30.0, 46.5, 27.0, 38.0), 0, 5.0))
    p.append(part(sw.box(29.0, 46.5, 19.5, 27.0), 0, 3.0))
    # The Pine View cafe under hipped glass.
    cafe = sw.box(46.5, 61.5, 22.0, 38.5)
    p.append(part(cafe, 0, 6.0))
    p.append(part(cafe, 6.0, 10.0, 4.0, 'hipped'))
    # Terraces at the south end.
    p.append(part(sw.box(46.5, 60.0, 38.5, 45.8), 0, 3.0))
    p.append(part(sw.box(61.5, 73.5, 25.0, 38.8), 0, 3.0))
    p.append(part(sw.box(61.5, 70.0, 19.0, 25.0), 0, 3.0))
    p.append(part(sw.box(46.5, 61.5, 19.0, 22.0), 0, 3.0))

    # The ground it covers: OpenStreetMap's outline, in metres east and north of the pin.
    outline = [(14.6, -81.4), (20.2, -78.3), (21.9, -80.9), (26.3, -74.7), (28.3, -66.7), (2.5, -35.1), (3.7, -9.0),
               (11.1, -9.0), (11.0, -3.7), (19.8, -4.0), (19.8, -8.1), (29.6, -9.1), (29.7, -4.1), (29.9, 3.7), (20.1, 4.7),
               (19.5, 2.2), (11.3, 2.6), (9.5, 7.4), (5.9, 7.5), (10.6, 55.3), (16.6, 49.7), (23.4, 53.8), (14.4, 66.9),
               (18.4, 71.2), (10.9, 80.5), (4.8, 76.6), (-3.3, 87.5), (-6.8, 87.8), (-10.1, 85.4), (-10.3, 82.1),
               (-6.2, 74.8), (-6.9, 70.5), (-2.6, 69.9), (-6.4, 65.4), (1.4, 56.4), (5.6, 59.9), (1.7, 21.5), (-0.8, 23.9),
               (-3.1, 23.5), (-3.5, 19.8), (-0.7, 15.5), (-3.2, 13.8), (-3.3, 11.1), (-6.6, 10.8), (-6.8, 4.3),
               (-8.1, -8.4), (-5.6, -9.3), (-7.7, -26.6), (-19.9, -34.9), (-1.4, -60.7), (-7.3, -65.3), (-1.3, -72.6),
               (0.7, -71.4), (2.6, -73.7), (6.2, -71.6)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]

    # Its mark: the entrance as seen from the forecourt, the gabled top on the hipped skirt, the round door, the stairs.
    mark = ['...#####...',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#..###..#.',
            '.#..#.#..#.',
            '.#..###..#.',
            '...#####...',
            '..#######..',
            '.#########.']
    # Seen from the forecourt, as in the photographs: the camera looks west up the stairs at the entrance.
    return {'o': [o + [o[0]]], 'p': p, 'v': 270, 'g': mark}
