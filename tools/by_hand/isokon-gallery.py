"""Isokon Gallery, in the Isokon (Lawn Road Flats) building, Lawn Road, Hampstead (Wells Coates, 1933-34; gallery 2014).

The gallery fills the building's former garage. The garage is not a separate structure: it is the single-storey wing
joined to the north end of the block, under one flat roof with the main entrance (Historic England list entry 1379280:
"attached garage to right"). So the whole building is drawn here. No other drawing covers it.

Sources: OpenStreetMap way 319837891 ("Isokon Flats"), which matches the Esri aerial closely and is kept as the
outline; the aerial (a long slab with a pale strip of galleries on its east side, a raised block at the north end and a
wide low flat roof to its east); Wikimedia Commons photographs "Isokon Building.jpg" (from the south-east: four
storeys, three cantilevered galleries and a roof canopy, the diagonal stairs at the south end, the glazed stair tower at
the north) and "Isokon Flats, Lawn Road, entrance and garage - geograph.org.uk - 2670957.jpg" (the low garage and
entrance under one flat roof in front of the stair tower). Published: 4 storeys and a roof penthouse, flat roof,
galleries on the main (east) elevation, external stairs to the left, stair tower to the right, garage attached at that
end (the list entry). Plan sizes come from the mapped outline (block about 45 m by 7.6 m with galleries, garage wing
about 18 m by 8.5 m). Every height is estimated from the photographs: storeys of about 2.9 m, the roof parapet at 12.2 m,
the penthouse at 15 m, the stair tower at 13.6 m, the garage at 3.4 m.

`along` runs up the block from its south-west corner towards the north-north-west (bearing 338); `out` runs east, from
the back wall (out = 0) towards Lawn Road; the gallery fronts are at out = 7.6, the garage front at out = 16.
"""


def draw(h):
    s = h.site(338, 51.5516311, -0.1620164)     # the south-west corner of the mapped outline
    part = h.part
    o = [s.ring([(0.0, 0.0), (0.2, 5.7), (1.8, 5.6), (1.8, 7.6), (2.1, 7.9), (7.3, 7.7), (7.3, 7.3), (29.8, 7.6),
                 (30.1, 15.4), (33.3, 16.1), (47.5, 16.1), (48.2, 5.5), (45.1, 5.7), (45.1, 0.5), (44.4, 0.1)])]
    p = []
    # The slab: four storeys of flats behind the galleries, flat roof with a low parapet.
    p.append(part(s.box(0.0, 45.0, 0.0, 6.0), 0, 12.2))
    # The galleries: solid concrete balustrades cantilevered along the east side at the three upper floors, and the roof
    # canopy over the top one.
    for z in (2.9, 5.8, 8.7):
        p.append(part(s.box(7.3, 31.0, 6.0, 7.6), z - 0.25, z + 1.05))
    p.append(part(s.box(7.3, 31.0, 6.0, 7.6), 11.5, 12.0))
    # The diagonal external stairs at the south end: a landing at each floor and a flight climbing to the next.
    for z in (0.0, 2.9, 5.8):
        p.append(part(s.box(1.8, 7.3, 5.8, 7.8), z + 2.65, z + 3.95))           # landing and balustrade
        p.append(part(s.box(1.8, 4.6, 6.0, 7.8), z + 1.2, z + 2.2))             # the flight, in two steps
        p.append(part(s.box(4.6, 7.3, 6.0, 7.8), z + 0.3, z + 1.3))
    # The penthouse on the roof at the north end.
    p.append(part(s.box(34.0, 44.5, 0.6, 5.4), 12.2, 15.0))
    # The stair tower at the north end of the galleries, its glazed strip facing Lawn Road.
    p.append(part(s.box(30.5, 35.0, 5.0, 9.0), 0, 13.6))
    # The former garage (the gallery since 2014) and the entrance: one storey under a flat roof that oversails the front.
    p.append(part(s.ring([(30.0, 7.6), (30.1, 15.4), (33.3, 16.1), (47.5, 16.1), (48.2, 5.5), (45.0, 5.6), (45.0, 7.6)]), 0, 3.0))
    p.append(part(s.ring([(30.0, 7.6), (30.1, 16.0), (33.3, 16.6), (47.6, 16.6), (48.2, 5.5), (45.0, 5.6), (45.0, 7.6)]), 3.0, 3.4))
    # The mark: the east front, galleries stacked over the diagonal stairs, the tower and the low garage to the right.
    g = ['.......###.',
         '##########.',
         '#........#.',
         '##########.',
         '.#.......#.',
         '##########.',
         '..#......#.',
         '##########.',
         '...#.....##',
         '....#....##',
         '###########']
    return {'o': o, 'p': p, 'v': 305, 'g': g}
