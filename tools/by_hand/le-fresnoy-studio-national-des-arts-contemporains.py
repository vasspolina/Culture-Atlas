"""Le Fresnoy, Studio national des arts contemporains, 22 rue du Fresnoy, Tourcoing (Bernard Tschumi, 1991-97, over the
leisure halls of the 1920s: cinema, dance hall, skating rink).

From the Wikimedia Commons photographs of the forecourt ("Tourcoing le fresnoy.jpg", "Tourcoing le fresnoy entree.jpg",
"Le-Fresnoy.jpg"), the one between the roofs ("Tourcoing le fresnoy toit.jpg"), Esri World Imagery from above, and
OpenStreetMap's cadastre outline (way 52350380, named for the studio). Published: the steel roof is about 100 by 80 m
(Archis; Archiweb), open on three sides, closed to the north, reaching out over the forecourt to the south-east; the
great nave inside is 10.6 m under its ceiling (Le Fresnoy's hire brochure). Estimated from the photographs: the walls and
old roofs under the new roof to about 12 m, the entrance block with its glazed restaurant ('Le Plateau') to 13 m, the
underside of the roof's trusses at about 20 m and its top at about 23.5 m. The elliptical openings in the roof ('clouds')
are not drawn: a part cannot have a hole. The old tiled roofs under it are left out, as no view shows their layout.

`along` runs with the long north-west side (beside the A22), from the west corner of the cadastre outline towards the
north; `out` runs square to it, across the building to the forecourt on the south-east. The walls stand at
out = 0..71 (the entrance block to 83); the roof runs along = -2..99, out = -2..84, from the aerial view.
"""


def draw(h):
    s = h.site(37, 50.6999805, 3.1538847)
    part = h.part
    p = []
    # Under the roof: the old halls and the new blocks, kept as one mass at the height of their walls and old roofs.
    p.append(part(s.box(-1.5, 42, -1.5, 71), 0, 12.0))
    p.append(part(s.box(42, 75, -1.5, 71), 0, 12.0))
    p.append(part(s.box(75, 95.5, -1.5, 30.5), 0, 12.0))
    p.append(part(s.box(75, 85, 30.5, 35), 0, 12.0))
    # The entrance block on the forecourt: concrete below, the glazed restaurant above, under the roof's overhang.
    p.append(part(s.box(42, 74, 71, 83), 0, 5.4))
    p.append(part(s.box(41, 75, 71, 84), 5.4, 13.0))
    # The grand stair up the face of the old halls to the walkways under the roof, in five flights.
    for i in range(5):
        a0 = 21 + i * 4
        p.append(part(s.box(a0, a0 + 4, 72, 77.5), 0, 2.5 + i * 2.1))
    # Columns carrying the roof where it stands free of the walls: along the forecourt and in the open north-east bay.
    for a in (2, 14, 26, 38):
        p.append(part(s.circle(a, 80.5, 0.5, 8), 0, 20.0))
    for a, o in ((86, 50), (86, 66), (86, 80.5), (97, 50), (97, 66), (97, 80.5), (97, 38)):
        p.append(part(s.circle(a, o, 0.5, 8), 0, 20.0))
    for a in (48, 60, 71):
        p.append(part(s.circle(a, 82, 0.5, 8), 13.0, 20.0))
    # The roof: a deep steel truss deck, about 100 by 80 m, its fascia thin at the edge.
    p.append(part(s.box(-2, 99, -2, 84), 20.0, 22.6))
    p.append(part(s.box(-2.5, 99.5, -2.5, 84.5), 22.6, 23.5))
    return {
        'o': [s.box(-2.5, 99.5, -2.5, 84.5)],
        'p': p,
        'v': 307,
        'g': [
            '...........',
            '###########',
            '###########',
            '.#...#...#.',
            '.#...#.####',
            '.#...#.####',
            '.#..##.####',
            '.#.###.####',
            '.#####.####',
            '######.####',
            '###########',
        ],
    }
