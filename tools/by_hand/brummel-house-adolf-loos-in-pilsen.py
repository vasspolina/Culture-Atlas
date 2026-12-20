"""Brummel House (Brummelův dům), Husova 741/58, Pilsen: an older house remodelled by Adolf Loos with Karel Lhota,
1928 to 1929, for Jan and Jana Brummel. The whole house is the family's (not a flat in a shared block); the Loos
interiors are on its first floor.

Sources: OpenStreetMap (node 9893929195 'Loosovy interiéry - Brummelův dům' at the pin; the two RÚIAN building ways
51017930 and 51017929, both tagged Wikidata Q38048099) and two Commons photographs of the street front
('Plzeň, Brummelův dům (01)' and '(04)', taken from the south-east and south-west).

The house is two blocks on the north side of Husova, flush with the pavement:
- the long block, way 51017930 (18 m along the street, 13 to 14 m deep): two storeys, a plain attic band above a
  cornice and a low roof behind it; a concrete balcony over the entrance, in the middle of the front;
- the west block, way 51017929 (8 m wide, 12.7 m deep): one storey taller, flat-topped, with a long cantilevered
  balcony and a canopy slab above it on its west side.
Plan sizes are the mapped outlines. No heights are published: all are estimated from the photographs, scaled from the
entrance door (about 2.5 m): long block walls 9.2 m, roof to 11 m; west block 13.2 m; entrance balcony 3.0 to 4.3 m,
1.2 m deep; west balcony 3.6 to 5.8 m and its canopy 8.3 to 8.8 m, about 1.5 m out. The east neighbour (a 2013 block
of flats) abuts the long block and is not drawn.

Frame: origin at the street corner where the two blocks meet; `along` runs east-south-east down Husova (bearing 98.6),
`out` is square to it, positive towards the street (south-south-west), so the house lies at negative `out`.
"""


def draw(h):
    s = h.site(98.6, 49.7460839, 13.3640869)
    P = h.part
    long_block = [[13.3640869, 49.7460839], [13.3643371, 49.7460596], [13.3643641, 49.7461876],
                  [13.3642202, 49.7462007], [13.3642175, 49.7461878], [13.3641118, 49.7461975],
                  [13.3640869, 49.7460839]]
    west_block = [[13.3639769, 49.7460941], [13.3640869, 49.7460839], [13.3641118, 49.7461975],
                  [13.3640041, 49.7462074], [13.3639769, 49.7460941]]
    outline = [[13.3639769, 49.7460941], [13.3640869, 49.7460839], [13.3643371, 49.7460596],
               [13.3643641, 49.7461876], [13.3642202, 49.7462007], [13.3642175, 49.7461878],
               [13.3640041, 49.7462074], [13.3639769, 49.7460941]]
    parts = [
        P(long_block, 0, 9.2),
        P(s.box(0.3, 17.9, -12.5, -0.3), 9.2, 11.0, 1.8, 'hipped'),    # low roof behind the attic band
        P(west_block, 0, 13.2),
        P(s.box(2.8, 10.7, 0, 1.2), 3.0, 4.3),                        # balcony over the entrance
        P(s.box(-9.5, -8.0, -12.2, -0.4), 3.6, 5.8),                  # west balcony
        P(s.box(-9.5, -8.0, -12.2, -0.4), 8.3, 8.8),                  # canopy over it
    ]
    g = [
        '.####......',
        '.####......',
        '#####......',
        '.####......',
        '.##########',
        '#####.##.##',
        '#####.##.##',
        '.##########',
        '.####.##.##',
        '.####.##.##',
        '.##########',
    ]
    return {'o': [outline], 'p': parts, 'v': 30, 'g': g}
