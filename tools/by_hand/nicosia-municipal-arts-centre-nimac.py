"""Nicosia Municipal Arts Centre (NiMAC), 19 Palias Ilektrikis, Nicosia: the old Nicosia power station (Palia
Ilektriki), stone and rendered industrial halls of the early twentieth century, converted into an arts centre by the
Municipality of Nicosia with the Pierides Foundation and opened in 1994.

The centre stands on the north side of Palias Ilektrikis, inside the Venetian walls. There is no mapped file; the
outlines were taken from OpenStreetMap (way 977529307, tagged as the arts centre, and the stone hall on the street
beside it, way 1092298078, which carries the same address, 19 Palias Ilektrikis, and the "Exhibitions" entrance node).
Sources: the Wikidata photograph (Commons, "Nicosia Municipal Arts Centre Nicosia Republic of Cyprus.jpg": the
stone gable with the entrance canopy), two Panoramax street views of 2025 (one looking north into the court at the grey
hall with its tall window and the yellow ashlar block, one along the street past the gable), and Esri satellite
imagery of the roofs: a long tiled roof with its ridge running with the street over the main hall, a lower tiled roof
over the block on the street, and the stone hall's gable turned to the street.

Nothing is published on dimensions. Plan positions are the mapped ones. Estimated from the photographs: the stone hall
7.5 m to the eaves and 10 m to the gable top; the main hall 9 m to the eaves and 12 m to the ridge; the yellow ashlar
block of three tall storeys 12.5 m, with a low tiled roof to 14 m; the wall of the court in front of the grey hall 9 m.
The building north of the stone hall (way 1092298076) is left out: nothing shows it belongs to the centre.

`along` runs east-south-east (bearing 104), with Palias Ilektrikis; `out` runs south-south-west, towards the street,
which passes at about out = 18. The origin is the record's pin, which stands on the main hall.
"""


def draw(h):
    s = h.site(104)
    part = h.part
    main = s.ring([
        (-18.6, -8.7), (-18.8, 8.2), (-8.6, 8.4), (-8.6, 14.7), (10.8, 14.5), (10.8, 6.5), (18.4, 6.6),
        (18.8, -8.3)])
    stone = s.ring([(-32.2, -0.2), (-31.8, 11.9), (-18.9, 11.9), (-18.7, -0.5)])
    p = []
    # The main hall of the power station, its tiled roof ridged with the street.
    p.append(part(s.ring([(-18.6, -8.7), (-18.7, 6.5), (18.4, 6.6), (18.8, -8.3)]), 0, 12.0, 3.0, 'gabled'))
    # The grey front of the hall onto the court, with its tall window.
    p.append(part(s.box(-18.7, -8.6, 6.5, 8.4), 0, 9.0))
    # The yellow ashlar block on the street, three tall storeys under a low tiled roof.
    p.append(part(s.box(-8.6, 10.8, 6.5, 14.6), 0, 14.0, 1.5, 'hipped'))
    # The stone hall on the street, its gable turned to it: the entrance to the exhibitions.
    q = part(stone, 0, 10.0, 2.5, 'gabled')
    q[6] = 1
    p.append(q)
    g = [
        '.....#.....',
        '....###....',
        '...#####...',
        '..#######..',
        '.#########.',
        '.###...###.',
        '.###...###.',
        '.#.......#.',
        '.#.##.##.#.',
        '.#.##.##.#.',
        '###########',
    ]
    return {'o': [main, stone], 'p': p, 'v': 14, 'g': g}
