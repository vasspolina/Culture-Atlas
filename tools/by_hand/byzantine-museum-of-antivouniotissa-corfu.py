"""Byzantine Museum of Antivouniotissa, Corfu: the church of the Virgin Antivouniotissa (late 15th century).

A tall single nave under a tiled gable roof, wrapped on three sides by a lower outer narthex: lean-to aisles along the
north and south, a higher room across the west end, and a slim wall belfry at the eastern end of the south side. The
museum has had the whole church since 1984.

Plan: OpenStreetMap (way 732206586 and its roof parts), checked on the Hellenic Cadastre's and Esri's aerials, with the
nave's west wall moved 2 m west to where the photograph and the aerials put it.
Heights: no survey is open here. They were solved with the plan from the photograph of the south side (hh.gr), and hold
to about half a metre: south aisle eaves 4.3 m, west room eaves 6.4 m, nave eaves 8.8 m, gable 11 m, belfry about 10 m.
The lane climbs about 1 m to the east; heights are from its western end. Estimated: the north aisle, taken as the south one;
the inner slopes of the lower roofs; the length of the belfry. The mapped apses at the east end are left out: no photograph
shows their height.

`along` runs east-south-east up the lane (bearing 103), `out` runs south-south-west across it.
"""


def draw(h):
    s = h.site(103, 39.62722, 19.9225)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None):
        p.append([[ring], base, top, rise, shape, to, 0])

    # The nave.
    p.append(part(box(-5.4, 14.3, -2.1, 7.6), 0, 8.8))
    roof(box(-5.4, 14.5, -2.4, 7.9), 8.8, 11, 2.2, 'gabled')
    # The room across the west end, its roof running on from the nave's at a lower level.
    p.append(part(s.ring([(-11.6, -2.1), (-5.4, -2.1), (-5.4, 7.6), (-8.6, 7.6)]), 0, 6.4))
    roof(s.ring([(-10.2, 2.75), (-5.4, 2.75), (-5.4, 7.8), (-8.6, 7.8)]), 6.4, 8.4, 2, 'skillion', 193)
    roof(s.ring([(-11.7, -2.3), (-5.4, -2.3), (-5.4, 2.75), (-10.2, 2.75)]), 6.4, 8.4, 2, 'skillion', 13)
    # The aisles under lean-to roofs.
    south = [(-8.6, 7.6), (12.6, 7.6), (12.6, 10.8), (-7.6, 11)]
    north = [(-12.2, -4), (-6.9, -6.3), (13.3, -5), (13.5, -2.1), (-11.6, -2.1)]
    for q, to in ((south, 193), (north, 13)):
        p.append(part(s.ring(q), 0, 4.3))
        roof(s.ring(q), 4.3, 5.4, 1.1, 'skillion', to)
    # The belfry: a wall that narrows as it goes up.
    p.append(part(box(12.6, 16, 10.8, 12), 0, 5.6))
    p.append(part(box(12.6, 15.2, 10.8, 12), 5.6, 7.8))
    p.append(part(box(12.6, 14.6, 10.8, 12), 7.8, 10))

    outline = s.ring([(-12.2, -4), (-6.9, -6.3), (13.3, -5), (13.5, -2.1), (14.3, -2.1), (14.3, 7.6), (12.6, 7.6), (12.6, 10.8), (16, 10.8),
                      (16, 12), (12.6, 12), (12.5, 10.8), (-7.6, 11)])
    # From the lane: the nave over the long low aisle, the belfry at the right.
    mark = ['.........##',
            '.######..##',
            '########.##',
            '########.##',
            '##.##.##.##',
            '###########',
            '###########',
            '#.##.##.###',
            '#.##.##.###',
            '###########']
    return {'o': [outline], 'p': p, 'v': 40, 'g': mark}
