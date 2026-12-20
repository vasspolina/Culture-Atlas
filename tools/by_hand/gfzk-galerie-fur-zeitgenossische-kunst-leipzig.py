"""GfZK, Galerie fuer Zeitgenoessische Kunst Leipzig, Karl-Tauchnitz-Strasse 9-11: two buildings in one garden.

The Herfurthsche Villa (Karl-Tauchnitz-Strasse 11, built 1894 for the publisher Edgar Herfurth, on the corner of
Ferdinand-Rhode-Strasse) was converted by Peter Kulka in 1996 to 1998, who added a flat cube on its garden side. The
exhibition building GfZK-2 (Karl-Tauchnitz-Strasse 9, as-if berlinwien: Grundei, Kaindl, Teckert; opened November
2004) stands about 30 m to the east: a single-storey flat building of polygonal segments, glazed bays between dark
closed walls, the segments at slightly different heights.

Sources: OpenStreetMap (both outlines, ways 44950352 and 44950342, which also tags the villa with a hipped roof and
the new building as flat), Esri satellite imagery (the villa's hipped roof over the front part and the flat dark roof
of the cube behind it, the new building's inner parapet lines), the Commons photographs "VillaHerfurthLeipzig.JPG"
(the west front on Ferdinand-Rhode-Strasse: two lower storeys over a rusticated base, a taller middle with an arched
top window, a terrace in front of the middle), "Leipzig GfZK 1.jpg" (villa and cube from the south-east lawn) and
"Gfzk Uebersichtsplan.jpg" (the site plan), and Wolfgang Thaler's photographs of GfZK-2 for the architects.
Published: the dates, architects, single storey of GfZK-2. Estimated from the photographs: villa eaves 9.8 m with a
hipped roof to 13 m (OpenStreetMap gives 12.8 m), the middle of the west front to 17.5 m, the cube 9 m, GfZK-2 4.5 m
with its larger eastern segments at 6 m.

`along` runs north-north-east (bearing 30), along the villa's west front; `out` runs east-south-east, from Ferdinand-
Rhode-Strasse into the garden. The west front is at out = -13.3 (its middle bay at -17.9, the terrace to -22), the
cube is at out = 2 to 14.6, GfZK-2 at out = 6 to 64. The pin stands on the villa.
"""

NEUBAU = [(12.3656203, 51.3342317), (12.365789, 51.3342224), (12.3659989, 51.3342495), (12.3660237, 51.3342254),
          (12.3661831, 51.3341698), (12.3661695, 51.334154), (12.3661988, 51.3341048), (12.3662315, 51.3340928),
          (12.3662397, 51.3340809), (12.3663235, 51.33396), (12.3661921, 51.333923), (12.3659441, 51.3339386),
          (12.3658668, 51.3340762), (12.3656578, 51.3341347), (12.3656203, 51.3342317)]


def draw(h):
    s = h.site(30, 51.33402, 12.36532)
    villa = [[12.365235, 51.333945], [12.365222, 51.333931], [12.365169, 51.333951], [12.365183, 51.333964],
             [12.365149, 51.333977], [12.365155, 51.333984], [12.365129, 51.333994], [12.365098, 51.333989],
             [12.365082, 51.334029], [12.365111, 51.334034], [12.365129, 51.334053], [12.365072, 51.334073],
             [12.365057, 51.334082], [12.365044, 51.334101], [12.365051, 51.334127], [12.365079, 51.334145],
             [12.365122, 51.33415], [12.3652, 51.334126], [12.365215, 51.334143], [12.365208, 51.334162],
             [12.365273, 51.334172], [12.365281, 51.334152], [12.365307, 51.334142], [12.365313, 51.334149],
             [12.365435, 51.334103], [12.365429, 51.334097], [12.365577, 51.33404], [12.365551, 51.334014],
             [12.365561, 51.33401], [12.365462, 51.333907], [12.365456, 51.333909], [12.365433, 51.333883],
             [12.365276, 51.333939], [12.36527, 51.333932], [12.365235, 51.333945]]
    neubau = [list(p) for p in NEUBAU]
    P = h.part
    parts = [
        # the villa: main body under a hipped roof
        P(s.box(-10.2, 11.3, -13.3, 2.0), 0, 13.0, 3.2, 'hipped'),
        # side projections of the wings
        P(s.box(-12.0, -10.2, -5.3, -0.9), 0, 9.8),
        P(s.box(11.3, 12.2, -7.6, 2.3), 0, 9.8),
        P(s.box(-10.7, -3.5, -14.8, -13.3), 0, 9.8),
        P(s.box(6.0, 9.8, -14.6, -13.3), 0, 9.8),
        # the taller middle of the west front, with its arched top storey
        P(s.box(-3.5, 6.0, -17.9, -6.0), 0, 17.5, 2.5, 'hipped'),
        # the terrace in front of the middle bay
        P(s.circle(1.0, -18.0, 4.3), 0, 1.8),
        # Kulka's flat cube on the garden side
        P(s.box(-9.3, 10.9, 2.0, 14.6), 0, 9.0),
        # GfZK-2: the whole polygon at 4.5 m, the larger eastern segments at 6 m
        [[neubau], 0, 4.5, 0, 'flat', None, 0],
        P(s.ring([(42.0, 24.0), (45.7, 28.1), (44.3, 31.0), (44.5, 43.6), (42.5, 43.7), (38.7, 48.2), (38.7, 50.8),
                  (37.9, 52.0), (29.1, 63.8), (21.0, 57.9), (13.9, 42.1), (24.4, 29.8), (23.8, 24.0)]), 4.5, 6.0),
    ]
    return {
        'o': [villa, neubau],
        'p': parts,
        'v': 120,
        'g': ['....###....',
              '....#.#....',
              '...#####...',
              '.#########.',
              '.#.#.#.#.#.',
              '.#########.',
              '.#.#.#.#.#.',
              '.#########.',
              '###########'],
    }
