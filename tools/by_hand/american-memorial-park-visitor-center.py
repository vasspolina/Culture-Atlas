"""American Memorial Park Visitor Center, Micro Beach Road, Garapan, Saipan (National Park Service, opened 2005): one
long hall under a green gabled roof, its north-west end an open porch on round columns before a glass gable, with
low flat-roofed wings in yellow render on both sides.

Sources: OpenStreetMap (way 388861028, named as the visitor center) for the plan; Esri aerial, only at zoom 17 here,
for the line of the long roof; photographs from the National Park Service's own pages (nps.gov/amme: the entrance,
and the long side with the flags) and Pacific Historic Parks, with the park's name over the door.
Nothing is published. ESTIMATED from the photographs: the wings 4.5 m (two and a half times the people at the door);
the hall's eaves 6.5 m and ridge 10.5 m (the long-side view: the ridge a little over twice the wings). The roof's front
edge tips up higher at the porch; that is left level. The mapped outline is coarse and the hall's sides are set from
the aerial, good to about 2 m.
`along` runs down the hall from the entrance, south-east (bearing 117); `out` runs to its right, south-west.
"""


def draw(h):
    s = h.site(117, 15.2158177, 145.7203715)
    hall = s.box(-14, 29, -7.5, 5.5)
    roof = s.box(-22, 29, -7.5, 5.5)      # one roof over the hall and the porch
    north = s.ring([(-13.2, -7.5), (-15.2, -14.6), (-5.0, -18.0), (-1.4, -7.5)])
    east = s.ring([(6.1, -7.5), (17.9, -10.5), (19.7, -7.5)])
    south = s.ring([(-15.4, 5.5), (-19.3, 11.2), (0.3, 21.6), (2.8, 20.6), (9.1, 7.0), (9.1, 5.5)])
    P = [h.part(hall, 0, 6.5), h.part(roof, 6.5, 10.5, 4.0, 'gabled'),
         h.part(north, 0, 4.5), h.part(east, 0, 4.5), h.part(south, 0, 4.5)]
    P += [h.part(s.circle(a, o, 0.6, 12), 0, 6.5) for a in (-20.5, -15.5) for o in (-6.0, 4.0)]
    o = s.ring([(-22, -7.5), (-13.2, -7.5), (-15.2, -14.6), (-5.0, -18.0), (-1.4, -7.5), (6.1, -7.5), (17.9, -10.5), (19.7, -7.5),
                (29, -7.5), (29, 5.5), (9.1, 5.5), (9.1, 7.0), (2.8, 20.6), (0.3, 21.6), (-19.3, 11.2), (-15.4, 5.5), (-22, 5.5)])
    return {'o': [o], 'p': P, 'v': 117, 'g': [
        '.....#.....',
        '....###....',
        '...#####...',
        '..#######..',
        '.#########.',
        '.#.#...#.#.',
        '##.#...#.##',
        '##.#...#.##',
        '##.#...#.##']}
