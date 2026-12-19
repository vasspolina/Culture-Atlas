"""Villa Arson, 20 avenue Stephen Liégeard, Nice: the 18th-century villa (built for the consul Peyre de la Coste, bought by
the Arson family in 1812) and the art school, art centre and residences that Michel Marot built round it on the hill of
Saint-Barthélemy (designed 1967 to 1970, opened 1972): pebble-clad concrete blocks stepped down the south slope on the
three terraces of the old garden, with gardens, patios and pyramid skylights on their roofs.

There is no mapped file for this record. OpenStreetMap outlines the whole school as one building (way 552544890, "Villa
Arson (arts plastiques)", about 7,500 m², 200 m long down the slope and 60 m wide) in three parts: the upper terrace
round the villa (way 552541612, 5 levels), the middle terrace (way 138947331, 4 levels) and the lower block at the south
end (way 552541617, 2 levels); the villa itself is way 552544891 (a 20 by 11 m block, hipped tile roof, levels 5 to 7).
These outlines fit the Esri satellite image and are used here, a few small notches left out; the whole outline is `o`.
The pin stands on the retaining wall between the upper and middle terraces, on the building.

Sources: French Wikipedia (17,000 m² built on a 2.3 ha plot; three levels on the south slope; ateliers lit by pyramid
skylights; walls clad in pebbles from the Var); Wikimedia Commons photographs: "Villa Arson - ancien batiment.jpg" and
"Les terrasses de la villa Arson (Nice) (5955445617).jpg" (the red villa from the south over the concrete terraces: a
ground floor half hidden by the terrace parapets, a main floor, a shaped parapet, a recessed attic and a low hipped
roof), "Lentrée de la villa Arson (Nice) (5954762236).jpg" (the entrance court on the north: pebble blocks about two
storeys high with skylights over them), "Les terrasses ... (5954199627).jpg" (stepped concrete cubes among pines on the
middle terrace), "Villa arson Nice.jpg" (rows of pyramid skylights on a roof); the Esri satellite image (the villa's
roof and its shadow; a block of about sixteen large pyramid skylights at the north-east corner and a taller flat block
south of it; the pebble roofs of the middle terrace with an inner street along their west side and big umbrella pines
west of that; ribbed white roofs and a grid of skylight boxes on the lower block) and the EU-DEM terrain heights (the
ground falls about 18 m from the entrance court on the north to the south end).

No heights are published. All heights are estimates, measured from the ground at the south end, so the terraces step
up the hill as they do: lower block 5 to 6.5 m; middle terrace 7 m under the pines, its pebble blocks 9 to 10.5 m; upper
terrace 12 m (the villa's ground floor); the pyramid atelier block 22.5 m (it stands about 6.5 m above the entrance
court) with skylights to 24 m; the flat block 20 m (from its shadow); the villa 22.5 m to its parapet, attic to 25 m,
roof to 27.5 m.

`along` runs east-north-east across the slope, along the villa's south front (bearing 64); `out` runs south-south-east,
down the slope, from the entrance court (out -64) to the south end (out 138).
"""

OUTLINE = [(-25.2, -63.8), (-24.6, -45.6), (-25.8, -45.5), (-25.7, -43.5), (-24.2, -43.6), (-22.0, 4.6), (-21.0, 30.4),
           (-18.3, 30.6), (-16.8, 66.7), (-7.9, 66.7), (-8.2, 70.2), (-16.6, 69.9), (-17.6, 92.1), (-18.1, 104.9),
           (-14.7, 105.0), (-14.6, 106.2), (-15.2, 106.3), (-15.3, 107.5), (-9.8, 107.7), (-10.0, 110.5), (-22.2, 109.9),
           (-23.2, 130.9), (-18.4, 131.2), (-18.8, 132.8), (-19.5, 133.0), (-19.9, 137.3), (-3.5, 138.2), (-3.3, 133.6),
           (-4.1, 133.6), (-4.0, 131.6), (-3.1, 131.6), (-2.3, 114.9), (-7.9, 114.6), (-7.8, 112.9), (-6.8, 113.0),
           (-6.6, 111.1), (-7.6, 110.9), (-7.3, 108.3), (-6.5, 108.3), (-6.4, 107.2), (-7.4, 107.1), (-7.3, 105.7),
           (-1.8, 106.0), (-1.4, 99.2), (-0.1, 99.2), (0.0, 100.2), (2.2, 100.2), (2.6, 93.0), (-3.6, 92.6), (-3.4, 90.4),
           (-2.4, 90.3), (-2.0, 78.9), (0.7, 79.0), (1.3, 88.8), (14.8, 88.4), (14.5, 71.8), (16.7, 71.5), (16.8, 72.6),
           (21.5, 72.4), (20.6, 43.6), (11.4, 43.8), (11.2, 45.0), (7.8, 45.1), (7.6, 39.0), (11.3, 38.9), (11.2, 41.8),
           (24.0, 41.3), (22.9, 5.6), (21.0, 5.5), (15.0, 5.7), (14.7, 3.1), (39.7, 1.7), (37.8, -52.8), (10.8, -51.9),
           (11.1, -43.6), (-3.2, -43.1), (-3.2, -44.1), (-7.6, -44.0), (-7.6, -42.9), (-9.4, -42.9), (-9.8, -56.1),
           (-10.3, -56.0), (-10.6, -64.3), (-20.1, -64.0), (-19.9, -58.0), (-20.9, -57.9), (-21.1, -63.9)]

# The three terraces as OpenStreetMap divides them, small notches left out.
UPPER = [(-22.0, 4.6), (39.7, 1.7), (37.8, -52.8), (10.8, -51.9), (11.1, -43.6), (-9.4, -42.9), (-9.8, -56.1),
         (-10.6, -64.3), (-25.2, -63.8), (-24.2, -43.6)]
MIDDLE = [(-22.0, 4.6), (14.7, 3.1), (15.0, 5.7), (22.9, 5.6), (24.0, 41.3), (20.6, 43.6), (21.5, 72.4), (14.5, 71.8),
          (14.8, 88.4), (1.3, 88.8), (0.7, 79.0), (-2.0, 78.9), (-2.4, 90.3), (-3.6, 92.6), (-17.6, 92.1),
          (-16.8, 66.7), (-18.3, 30.6), (-21.0, 30.4)]
LOWER = [(-17.6, 92.1), (-3.6, 92.6), (2.6, 93.0), (2.2, 100.2), (-1.4, 99.2), (-1.8, 106.0), (-7.3, 105.7),
         (-7.6, 110.9), (-2.3, 114.9), (-3.1, 131.6), (-3.5, 138.2), (-19.9, 137.3), (-23.2, 130.9), (-22.2, 109.9),
         (-10.0, 110.5), (-9.8, 107.7), (-15.3, 107.5), (-18.1, 104.9)]
VILLA = [(-16.7, -30.0), (-16.7, -19.1), (3.3, -19.7), (3.3, -30.0)]


def draw(h):
    s = h.site(64, 43.720797, 7.253167)
    part = h.part
    p = []
    # The three terraces, stepping up the hill to the north.
    p.append(part(s.ring(LOWER), 0, 5.0))
    p.append(part(s.ring(MIDDLE), 0, 7.0))
    p.append(part(s.ring(UPPER), 0, 12.0))
    # The lower block: the big flat roof at the south end, and the ribbed white roofs of the halls on the middle terrace's
    # south edge.
    p.append(part(s.box(-22.5, -3.3, 115, 137.5), 5.0, 6.5))
    p.append(part(s.box(-16.5, 1.5, 80, 99), 5.0, 8.0))
    p.append(part(s.box(2, 14.5, 72, 88), 7.0, 8.5))
    # The middle terrace: pebble-clad blocks along the inner street, the upper one higher, and the stepped concrete cubes
    # standing among the pines.
    p.append(part(s.ring([(9, 4.5), (22.9, 5.6), (24.0, 41.3), (9, 41.5)]), 7.0, 10.5))
    p.append(part(s.ring([(9, 43.8), (20.6, 43.6), (21.4, 71.8), (9, 71.8)]), 7.0, 9.0))
    for a0, a1, o0, o1, top in ((0, 6, 14, 20, 10.0), (-6, -1, 22, 27, 9.5), (2, 7, 30, 35, 9.0), (-12, -7, 50, 55, 9.0)):
        p.append(part(s.box(a0, a1, o0, o1), 7.0, top))
    # The upper terrace: the atelier block with its pyramid skylights at the north-east corner, the flat block south of
    # it, the lower roofs between, and a small block on the north-west.
    p.append(part(s.box(11, 36, -53, -37), 12.0, 22.5))
    for i in range(4):
        for j in range(4):
            a, o = 13.6 + 5.0 * i, -50.9 + 3.9 * j
            p.append(part(s.box(a - 2.0, a + 2.0, o - 1.7, o + 1.7), 22.5, 24.0, 1.5, 'pyramidal'))
    p.append(part(s.box(11, 29, -37, -24), 12.0, 17.5))
    p.append(part(s.box(29, 39, -28, -14), 12.0, 20.0))
    p.append(part(s.box(-21, -11, -63, -54), 12.0, 16.0))
    # The villa: ground floor and main floor to the shaped parapet, the recessed attic, the low hipped roof.
    p.append(part(s.ring(VILLA), 12.0, 22.5))
    p.append(part(s.ring([(-16.1, -29.4), (-16.1, -19.7), (2.7, -20.2), (2.7, -29.4)]), 22.5, 25.0))
    p.append(part(s.ring([(-16.9, -30.2), (-16.9, -18.9), (3.5, -19.5), (3.5, -30.2)]), 25.0, 27.5, 2.5, 'hipped'))
    o = s.ring(OUTLINE)
    # Its mark on the map: the red villa with its attic and hipped roof, over the terrace walls.
    mark = ['...........',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..##.#.##..',
            '..#######..',
            '###.....###',
            '###########',
            '#.###.###.#',
            '###########']
    # Seen from the terraces below, as in the photographs: the camera looks north-north-west up the slope at the villa.
    return {'o': [o], 'p': p, 'v': 334, 'g': mark}
