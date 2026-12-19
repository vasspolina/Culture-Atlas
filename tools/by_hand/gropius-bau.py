"""Gropius Bau (Martin-Gropius-Bau, formerly the Kunstgewerbemuseum), Berlin (Martin Gropius and Heino Schmieden, 1877
to 1881; rebuilt after war damage by Winnetou Kampmann and Ute Westrom, 1978 to 1981; renovated 1998 to 2000).

OpenStreetMap outlines the block well (relation 11516702, "Gropius-Bau", height 26) with the entrance porch on
Niederkirchnerstrasse and the stair tower on the south side, but stands it as one flat slab, and the mapped file had
turned its two light courts into solid blocks. Here the mapped outline is kept, in a frame laid on its north-west
corner, and the roof is drawn from an Esri World Imagery vertical view and two Wikimedia Commons views from above
("Berlin Hi-Flyer Sept14 views03.jpg", "Aerial view of Topographie des Terrors and Martin Gropius-Bau.JPG"), with
the street view "Gropius Bau Berlin 1.jpg". The block is nearly square, 70 by 70 m, under a heavy cornice; above it a
grey roof band about 5 m wide slopes up to a flat terrace; sunk in the terrace are the hipped glass roof of the
central Lichthof (OSM: 32 by 23 m), the smaller glass roof of the entrance vestibule north of it, and two light courts
beside the vestibule. The stair tower in the middle of the south front carries a low pyramid roof at cornice level; the
north porch is two storeys with a pediment. Published: overall height 26 m (OSM), the Lichthof about 26 m high
(German Wikipedia); plan dimensions from the mapped outline. Estimated from the photographs (storeys for scale):
cornice 22.5 m, terrace 25 m, Lichthof roof from 22.5 to 27 m, vestibule roof to 26.5 m, porch 13.5 m, tower roof
26 m. `along` runs east along the Niederkirchnerstrasse (north) front from the north-west corner; `out` runs south,
towards the Topographie des Terrors gardens. The north front is at out = 0, the south front at out = 70.
"""


def draw(h):
    s = h.site(84.8, 52.5070068, 13.3813702)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The roof band: four mitred strips from the cornice wall, each sloping up and inwards to the terrace.
    band = [([(0, 0), (70, 0), (65, 5), (5, 5)], 354.8),
            ([(70, 0), (70, 70), (65, 65), (65, 5)], 84.8),
            ([(70, 70), (0, 70), (5, 65), (65, 65)], 174.8),
            ([(0, 70), (0, 0), (5, 5), (5, 65)], 264.8)]
    for pts, falls in band:
        p.append([[s.ring(pts)], 0, 25.0, 2.5, 'skillion', round(falls), 0])
    # The terrace inside the band, built round the Lichthof, the vestibule and the two light courts.
    box(5, 65, 5, 15, 0, 25.0)                     # north range
    box(5, 65, 55, 65, 0, 25.0)                    # south range
    box(5, 18.5, 15, 55, 0, 25.0)                  # west range
    box(51.5, 65, 27, 55, 0, 25.0)                 # east range, south of the east court
    box(57.5, 65, 15, 27, 0, 25.0)                 # east range, beside the east court
    box(18.5, 28, 25, 31, 0, 25.0)                 # behind the west court
    box(41, 49.5, 15, 31, 0, 25.0)                 # between the vestibule and the east court
    box(49.5, 51.5, 27, 31, 0, 25.0)               # behind the east court
    box(28, 41, 29.5, 31, 0, 25.0)                 # between the vestibule and the Lichthof
    # The two light courts stay open to the sky: west 18.5 to 28 by 15 to 25, east 49.5 to 57.5 by 15 to 27.
    # The Lichthof under its hipped glass roof, sunk in the terrace.
    box(18.5, 51.5, 31, 55, 0, 27.0, 4.5, 'hipped')
    # The vestibule's glass roof, north of the Lichthof.
    box(28, 41, 15, 29.5, 0, 26.5, 4.0, 'hipped')
    # The entrance porch on Niederkirchnerstrasse, two storeys, its pediment facing north.
    p.append([[s.box(29.7, 40.7, -4.9, 0.5)], 0, 13.5, 2.5, 'gabled', None, 1])
    # The stair tower in the middle of the south front, with its low pyramid roof.
    box(27.4, 43, 59, 75.5, 0, 26.0, 3.5, 'hipped')
    outline = [s.ring([(0, 0), (29.7, 0), (29.7, -4.9), (40.7, -4.9), (40.7, 0), (70, 0), (70, 70),
                       (43, 70), (43, 75.5), (27.4, 75.5), (27.4, 70), (0, 70)])]
    # Its mark: the cornice, the mosaic storey, and the portal with its pediment.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#.#######.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    # From Niederkirchnerstrasse, looking south at the entrance front.
    return {'o': outline, 'p': p, 'v': 175, 'g': mark}
