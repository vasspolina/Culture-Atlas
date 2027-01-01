"""CARMA, Centre d'art et de recherche de Mana, Avenue Mirella Jean-Élie, Mana (built 2012-2014).

From photographs of the building with the centre's round emblem on its end wall (French Wikipedia's article on
the centre, guyane-art-factory.fr, carnetdetipiment.com): one long two-storey timber hall under a tiled roof
with deep eaves, the roof tilting up into a visor over the end wall that faces the avenue. The plan is the
cadastre footprint in OpenStreetMap, 13 by 45 m, beside the node that names the centre; the Esri aerial view
(zoom 17 only) shows the long tiled roof on it. Heights are read from the photographs against the door and the
two storeys: eaves about 5.8 m, ridge about 8.6 m, the visor's edge about 8.2 m. That the emblem wall is the
north end is inferred from the flat-roofed neighbour seen at its right, which the map shows at the north-west.
`along` runs east-south-east along the emblem wall, `out` runs south-south-west down the hall's length.
"""


def draw(h):
    s = h.site(111.7, 5.6691112, -53.7838832)
    part = h.part
    p = []
    # The two-storey hall, its walls set in under the eaves.
    p.append(part(s.box(-3.7, 6.6, -5.5, 36.3), 0, 5.8))
    # The tiled roof, ridge down the length, and the visor that tilts up over the emblem wall.
    p.append(part(s.box(-5.2, 8.1, -2.0, 37.8), 5.6, 8.6, 3.0, 'gabled'))
    p.append(s.slope(((-5.2, -2.0), (8.1, -2.0)), ((-5.2, -8.5), (8.1, -8.5)), 5.8, 8.2))
    mark = ['###########',
            '.#########.',
            '..#######..',
            '..#..#..#..',
            '..#######..',
            '.####.####.',
            '..###.###..']
    # Seen from the avenue side: the camera looks south-south-west at the emblem wall.
    return {'o': [s.box(-5.2, 8.1, -7.0, 37.8)], 'p': p, 'v': 202, 'g': mark}
