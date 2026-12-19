"""Montgomery Museum of Fine Arts, 1 Museum Drive, Blount Cultural Park, Montgomery, Alabama (Barganier, Davis and
Sims, opened 1988; addition 1993; Education Wing 2007).

A brick museum on the east bank of the park's lake, its long lake front facing west-south-west. In the middle stands
a white stone entrance pavilion with a metal-ribbed dome on a brick drum behind it and a short pergola in front. To
the north-north-west is a brick block with a recessed glass corner, set forward toward the water. To the
south-south-east runs a long brick gallery wing under a low metal roof, with a brick pavilion whose gable faces the
lake. A long white pergola stands on the terrace edge above the water and runs into a second gabled wing that reaches
the lake. The landward half is a set of flat-roofed brick boxes facing the car park.

Sources: OpenStreetMap way 129382639 "Montgomery Museum of Fine Arts" (one outline, no parts, no heights), which
matches the Esri World Imagery aerial to about 1 m. The outline is kept as `o`. The volumes inside it are read from
that aerial: the dome (12.4 m across), the pavilion, the two gabled wings with their ridges toward the lake, the long
metal roof, the pergolas and the flat boxes behind. Photographs seen: Wikimedia Commons "Montgomery Museum of Fine Arts
01" and "02" (from the lake's north bank), and Carol M. Highsmith's "Montgomery Museum of Fine Arts, Montgomery,
Alabama" (LCCN2010637695) and "Montgomery Museum of Fine Art" (LCCN2010639998), both from across the lake. Published:
the architect and the dates (Wikipedia). Estimated, all heights, by scaling the photographs from the terrace railings
(about 1.07 m) and pergola columns: the stone pavilion 11 to 13 m, the dome to 19 m, the brick blocks 7.5 to 10 m,
the gabled wings 10 to 11.5 m at the ridge, the pergolas 5.4 m. The landward boxes are seen only from above, and their
heights are guesses.

Frame: h.site(149) at the pin: `along` runs south-south-east along the lake front, from the glass-cornered block
toward the end pavilion; `out` runs west-south-west, toward the lake. The pavilion's middle is at along -12.5. The
lake front is at out 31 and the pergola's outer edge at out 49.5. The pin sits on the main gallery block.
"""

OUTLINE = [(-39.4, 44.0), (-27.1, 44.0), (-27.1, 30.9), (14.7, 30.9), (14.7, 45.3), (29.0, 45.3), (29.0, 32.7),
           (45.4, 32.7), (45.4, 35.3), (52.5, 35.3), (52.5, 16.7), (32.4, 16.7), (32.4, 12.7), (27.5, 12.8),
           (27.5, -9.2), (45.5, -9.2), (45.5, -24.6), (27.4, -24.6), (27.4, -28.0), (20.0, -28.0), (20.0, -30.7),
           (12.6, -30.7), (12.6, -44.2), (5.0, -44.2), (5.0, -34.6), (-18.3, -34.6), (-18.3, -44.0), (-26.6, -44.0),
           (-26.6, -39.1), (-49.6, -39.1), (-49.6, -9.8), (-40.9, -9.8), (-40.9, 14.6), (-30.9, 14.5), (-30.9, 31.1),
           (-39.4, 31.1)]


def draw(h):
    s = h.site(149)
    part = h.part
    box = s.box
    p = []
    # The main gallery block behind the lake front, flat-roofed, the tallest of the brick boxes.
    p.append(part(box(-41.0, 25.8, -7.5, 19.5), 0, 10.0))
    # North-north-west: the brick block with the recessed glass corner, set forward toward the lake, and its link.
    p.append(part(box(-39.4, -27.1, 30.9, 44.0), 0, 8.5))
    p.append(part(box(-40.9, -27.1, 14.5, 30.9), 0, 8.0))
    p.append(part(box(-27.1, -20.5, 19.5, 30.9), 0, 8.0))
    # The stone entrance pavilion: a projecting middle bay between two lower side bays.
    p.append(part(box(-20.5, -16.5, 19.5, 31.0), 0, 11.0))
    p.append(part(box(-8.5, -4.5, 19.5, 31.0), 0, 11.0))
    p.append(part(box(-16.5, -8.5, 19.5, 31.8), 0, 13.0))
    # The dome on its brick drum, behind the pavilion.
    p.append(part(s.circle(-12.5, 25.3, 6.6), 0, 14.0))
    p.append(part(s.circle(-12.5, 25.3, 6.2), 14.0, 19.0, 5.0, 'dome'))
    # The short pergola in front of the pavilion: four columns and the beams.
    for a in (-15.6, -9.4):
        for o in (32.4, 35.0):
            p.append(part(s.circle(a, o, 0.35, 8), 0, 4.6))
    p.append(part(box(-16.2, -8.8, 31.8, 35.6), 4.6, 5.4))
    # South-south-east: the long gallery wing under its low metal roof, in two stretches either side of the cross wing.
    p.append(part(box(-4.5, 17.5, 19.5, 30.9), 0, 10.0, 2.2, 'hipped'))
    p.append(part(box(25.5, 45.4, 16.7, 30.0), 0, 10.0, 2.2, 'hipped'))
    p.append(part(box(25.8, 32.4, -9.2, 16.7), 0, 8.0))
    # The gabled wing that reaches the lake, its gable on the water, with low flanking rooms.
    p.append(part(box(17.5, 25.5, 19.5, 51.0), 0, 11.0, 2.6, 'gabled'))
    p.append(part(box(14.7, 17.5, 30.9, 45.3), 0, 5.0))
    p.append(part(box(25.5, 29.0, 30.0, 45.3), 0, 5.0))
    # The end pavilion, its gable to the lake.
    p.append(part(box(45.4, 52.5, 16.7, 35.3), 0, 11.5, 3.0, 'gabled'))
    # The long pergola on the terrace edge above the water: a row of columns on the lake side and the beams.
    for a in (-5.2, -1.6, 2.0, 5.6, 9.2, 12.8):
        p.append(part(s.circle(a, 48.9, 0.35, 8), 0, 4.6))
    p.append(part(box(-6.0, 17.5, 44.0, 49.5), 4.6, 5.4))
    # The landward boxes toward the car park, flat-roofed.
    p.append(part(box(-49.6, -18.3, -39.1, -7.5), 0, 7.5))
    p.append(part(box(-41.0, -24.0, -18.0, -7.5), 7.5, 9.0))
    p.append(part(box(-26.6, -18.3, -44.0, -39.1), 0, 6.0))
    p.append(part(box(-18.3, 5.0, -34.6, -7.5), 0, 9.5))
    p.append(part(box(5.0, 12.6, -44.2, -30.7), 0, 6.0))
    p.append(part(box(5.0, 27.4, -28.0, -7.5), 0, 9.0))
    p.append(part(box(12.6, 20.0, -30.7, -28.0), 0, 6.0))
    p.append(part(box(27.4, 45.5, -24.6, -9.2), 0, 6.5))
    # Its mark: the stone pavilion under its dome, the low brick block to one side, the long wing and its gable to the other.
    mark = ['....###....',
            '...#####...',
            '...#####.#.',
            '##.########',
            '###########',
            '###.#.#.###',
            '###########']
    # From across the lake, looking east-north-east at the lake front, a little from the north as the photographs are.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 70, 'g': mark}
