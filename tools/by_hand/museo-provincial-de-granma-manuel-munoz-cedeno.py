"""Museo Provincial de Granma Manuel Munoz Cedeno: Calle Maceo 55, Bayamo, on the north-west side of Maceo facing
Parque Carlos Manuel de Cespedes, between the Casa Natal de Carlos Manuel de Cespedes (to the north-east) and a yellow
three-storey house (to the south-west). Built 1927-29 as the seat of the Bayamo Social club, in the eclectic style of
the decade, on the site of the house where the composer Manuel Munoz Cedeno was born; museum since 19 October 1982.

Sources: the record (EcuRed: address, 1927-29, Bayamo Social, eclectic); OpenStreetMap way 397329703 (tagged "Museo
Provincial", Maceo), whose outline is kept as the footprint, with way 402270481 (the Casa Natal) beside it to the
north-east; a street photograph of the Maceo front (visitarcuba.org, looking north-east along the street, the
"MUSEO PROVINCIAL Munoz Cedeno" lettering on the attic), which shows a two-storey front of three bays behind a double
colonnade: four round columns on the ground floor carrying a deep entablature, four columns above it with
balustraded balconies between them, and a cornice and attic carrying the name, the top at about the third-floor level
of the three-storey house next door; and Esri aerial imagery (zoom 18, shifted about 2 m south-east of the outline),
which shows a flat front block, tiled roofs behind it and a light-coloured low roof at the back of the north-east
half.
Published: the address, the dates, the style. Measured from the outline: the 12.3 m front, the 28 to 31 m depth.
Estimated: the double portico 3 m deep, the ground-floor columns 5 m, the entablature to 6 m, the upper columns to
9 m, the attic to 10.4 m (scaled from the photograph against the house next door), the main block 9.6 m and 12 m
deep behind the portico, the rear tiled range at 6.5 m and the low rear roof at 4.5 m (from the aerial view only).
`along` runs south-west along the Maceo front (bearing 220.3) and `out` north-west into the building, both from the
east corner of the front, where it meets the Casa Natal. The pin (along 4.4, out 32.5) is about 2 m behind the back
wall.
"""


def draw(h):
    s = h.site(220.31, 20.3738408, -76.6497352)
    part = h.part
    box = s.box
    p = []
    # The double portico on Maceo: four round columns below, an entablature, four columns above, the lettered attic.
    for a in (0.5, 4.3, 8.0, 11.8):
        p.append(part(s.circle(a, 0.5, 0.35, 12), 0, 5.0))
        p.append(part(s.circle(a, 0.5, 0.3, 12), 6.0, 9.0))
    p.append(part(box(0, 12.3, 0, 3), 5.0, 6.0))
    p.append(part(box(0.9, 11.4, 0, 1.0), 6.0, 7.0))          # the balustraded balconies between the upper columns
    p.append(part(box(0, 12.3, 0, 3), 9.0, 10.4))
    # The main block behind the portico, two tall storeys under a flat roof.
    p.append(part(box(0, 12.3, 3, 15), 0, 9.6))
    # Behind it: a tiled range over the south-west half, a low flat roof over the north-east half.
    p.append(part(s.ring([(6.0, 15), (11.3, 15), (10.2, 30.6), (6.0, 29.8)]), 0, 6.5, 1.3, 'gabled'))
    p.append(part(s.ring([(-0.8, 15), (6.0, 15), (6.0, 29.8), (-1.5, 28.4)]), 0, 4.5))
    # The ground it covers: OpenStreetMap's outline.
    o = s.ring([(0.0, 0.0), (6.4, 0.0), (12.3, 0.0), (10.2, 30.6), (-1.5, 28.4)])
    # Its mark: the Maceo front, lettered attic, upper colonnade with balconies, entablature, the ground colonnade.
    mark = ['.#########.',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '###########',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    # Seen from Parque Cespedes, looking north-west at the front.
    return {'o': [o], 'p': p, 'v': 310, 'g': mark}
