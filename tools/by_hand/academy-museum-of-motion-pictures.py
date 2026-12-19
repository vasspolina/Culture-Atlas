"""Academy Museum of Motion Pictures, 6067 Wilshire Boulevard at Fairfax Avenue, Los Angeles.

Two buildings joined by glass bridges: the Saban Building, the former May Company department store (Albert C. Martin
Sr. with Samuel Marx, 1939, Streamline Moderne), restored by Renzo Piano with Kulapat Yantrasast; and Piano's Sphere
(opened 2021) behind it to the north, a concrete ball holding the David Geffen Theater, lifted over a piazza and capped
by the glass dome of the Dolby Family Terrace. The pin falls in the Sphere. The Saban Building's famous face is its
corner on Wilshire and Fairfax: a gold-tiled cylinder standing in a black portal whose curved lintel rises above the
roof. LACMA's own drawing (lacma-los-angeles.py) leaves these buildings out; nothing here overlaps it.

Positions are OpenStreetMap's: the Saban outline (way 426357430, LA County building survey), the Sphere building and
its parts (way 1360732450, parts 913293589, 1113417080, 1360732451) and the three bridges (ways 1113417082-4),
converted to metres east and north of the pin. Published: the Sphere is 130 ft (39.6 m) tall (Wikipedia, also the
height OpenStreetMap carries) and about 150 ft across (Architectural Record, Archpaper; its mapped outline is 43 m),
floating at least 10 ft over the piazza (Archpaper); the Saban portal's top, 34.8 m, is the LA County survey height.
Estimated from photographs (Wikimedia Commons: "The May Company Building 2021", "Highsmithmaycompanywilshire",
"Fairfax and Wilshire, LA 2021", "The Sphere Academy Museum 2021", "Academy Museum of Motion Pictures (February
2025)"): the Saban's roof at 27 m over a dark ground-floor band and canopy at about 6 m; the corner cut back about
20 m wide, the cylinder about 13 m across, gold from 7 to 31 m, the lintel 31.6 to 33.2 m between pylons to 34.8 m;
the Sphere's centre at 18 m with its underside cut flat at 3.5 m over six supports (their number and places are
guessed: sources say four or eight); the concrete wing between the Sphere and the Saban to 29 m, the terrace level;
the bridges at about 6.5 to 10 m and 20 to 23.5 m.

Frames: `s` is east (out) and north (along) of the pin; `c` stands at the Saban's street corner, `along` running into
the building on the corner's bisector (bearing 49) and `out` to its right, toward Wilshire.
"""
import math

# OpenStreetMap outlines, metres (east, north) of the pin.
SABAN = [(2.5, -34.6), (24.3, -37.7), (24.9, -38.6), (32.9, -39.8), (34.1, -40.8), (34.4, -41.9), (35.4, -60.6), (36.2, -61.1),
         (36.4, -64.3), (35.4, -64.6), (35.7, -77.2), (37.0, -77.8), (37.8, -78.5), (37.9, -82.5), (37.2, -85.0), (36.1, -86.8),
         (33.9, -88.5), (30.9, -89.0), 'CORNER', (-39.0, -35.8), (-38.8, -34.7), (-38.1, -34.1), (-36.8, -34.0),
         (-36.4, -32.1), (-35.6, -30.9), (-34.3, -30.5), (-27.8, -31.4), (-27.5, -30.8), (-26.4, -30.5), (-17.4, -31.9),
         (-14.7, -32.2), (-3.7, -33.7), (-1.9, -34.0), (0.4, -34.3)]
CORNER_OSM = [(-34.7, -79.3), (-38.0, -76.6), (-39.0, -74.0)]
SPHERE_BLDG = [(-15.8, -20.6), (-13.9, -7.5), (-15.4, -4.0), (-16.4, 0.0), (-16.3, 5.6), (-14.4, 11.9), (-10.7, 17.4),
               (-5.5, 21.5), (-1.9, 23.1), (1.9, 24.0), (2.3, 26.0), (5.7, 26.4), (8.4, 26.1), (10.7, 25.6), (13.3, 24.7),
               (13.4, 22.4), (19.3, 18.7), (23.3, 13.8), (25.9, 7.5), (26.4, 1.2), (24.8, -5.4), (21.4, -11.2), (20.0, -25.7),
               (2.2, -23.0), (-2.0, -22.4), (-13.1, -21.0)]
WING = [(21.4, -11.2), (20.0, -25.7), (2.2, -23.0), (-2.0, -22.4), (-13.1, -21.0), (-15.8, -20.6), (-13.9, -7.5), (-12.0, -10.5),
        (-6.7, -15.4), (-0.6, -17.9), (5.9, -18.8), (12.1, -17.6), (17.8, -14.5)]
BRIDGES = [([(-17.4, -31.9), (-15.8, -20.6), (-13.1, -21.0), (-14.7, -32.2)], 6.5, 10.0),
           ([(-3.7, -33.7), (-2.0, -22.4), (2.2, -23.0), (0.4, -34.3)], 6.5, 10.0),
           ([(2.5, -34.6), (4.7, -19.1), (0.4, -18.5), (-1.9, -34.0)], 20.0, 23.5)]
SPHERE_C, R = (5.0, 2.45), 21.5      # the Sphere's middle, east/north of the pin, and its radius
ZC = 18.0                            # the height of its middle
CORNER = (-39.0, -78.66)             # where Wilshire's and Fairfax's building lines meet


def draw(h):
    s = h.site(0)
    part = h.part

    def en(pts):
        return s.ring([(n, e) for e, n in pts])
    lon, lat = s.at(CORNER[1], CORNER[0])
    c = h.site(49.2, lat, lon)
    p = []

    # The Saban Building. Its ground floor fills the whole mapped outline, under the canopy.
    i = SABAN.index('CORNER')
    full = SABAN[:i] + CORNER_OSM + SABAN[i + 1:]
    p.append(part(en(full), 0, 6.5))
    # Above it the five-storey limestone block (glazed on its north side since 2021), its street corner cut back for the portal.
    upper = [s.at(n, e) for e, n in SABAN[:i]] + [c.at(8.7, 10.0), c.at(8.7, -10.0)] + [s.at(n, e) for e, n in SABAN[i + 1:]]
    p.append(part(upper + [upper[0]], 6.5, 27.0))
    # The canopy: a dark band about 2 m deep along Wilshire and Fairfax and round the cylinder's foot.
    wil = h.site(98.4, lat, lon)
    fai = h.site(0, lat, lon)
    p.append(part(wil.box(13.0, 67.0, -0.3, 2.2), 5.6, 6.6))
    p.append(part(fai.box(13.0, 42.5, -2.2, 0.3), 5.6, 6.6))
    p.append(part(c.circle(8.7, 0, 8.2), 5.6, 6.6))
    # The corner: the black portal (two pylons to 34.8 m, the lintel between them) and the gold cylinder standing in it.
    p.append(part(c.box(7.5, 10.5, 6.9, 10.0), 6.6, 34.8))
    p.append(part(c.box(7.5, 10.5, -10.0, -6.9), 6.6, 34.8))
    p.append(part(c.box(7.5, 10.5, -6.9, 6.9), 31.6, 33.2))
    p.append(part(c.box(7.5, 10.5, -6.9, -5.2), 33.2, 34.2))
    p.append(part(c.box(7.5, 10.5, 5.2, 6.9), 33.2, 34.2))
    p.append(part(c.circle(8.7, 0, 6.8), 6.6, 9.5))
    p.append(part(c.circle(8.7, 0, 6.5), 9.5, 31.0))

    # The Sphere: supports under it, its concrete belly in bands, and the upper half to the top of the glass dome.
    ca, co = SPHERE_C[1], SPHERE_C[0]
    for k in range(6):
        t = math.radians(30 + 60 * k)
        p.append(part(s.circle(ca + 10.5 * math.cos(t), co + 10.5 * math.sin(t), 1.3, 12), 0, 4.0))
    zs = [3.5, 6.5, 9.5, 12.5, 15.5, ZC]
    for z0, z1 in zip(zs, zs[1:]):
        r = math.sqrt(R * R - (ZC - (z0 + z1) / 2) ** 2)
        p.append(part(s.circle(ca, co, r), z0, z1))
    p.append(part(s.circle(ca, co, R), ZC, ZC + R, R, 'dome'))
    # The concrete wing on its south side, up to the terrace, and the glass bridges across to the Saban Building.
    p.append(part(en(WING), 0, 29.0))
    for ring, z0, z1 in BRIDGES:
        p.append(part(en(ring), z0, z1))

    outline = [en(full), en(SPHERE_BLDG)]
    # Its mark: the gold cylinder in the black portal under its curved lintel.
    mark = ['#.........#',
            '##.......##',
            '###########',
            '#..#####..#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#',
            '#..#####..#',
            '###########']
    # Seen from the corner of Wilshire and Fairfax, looking north-east at the cylinder, the Sphere behind to the left.
    return {'o': outline, 'p': p, 'v': 40, 'g': mark}
