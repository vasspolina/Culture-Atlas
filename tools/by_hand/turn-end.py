"""Turn End, Middle Turn and The Turn, Townside, Haddenham: Peter Aldington's three houses, designed 1963 and built
1964-68 by Aldington and his wife Margaret, Turn End being their own house and the largest (listed Grade II*).

Sources: the Historic England / Buckinghamshire HER listing text (single storey, roughly rendered Durox block walls,
shallow monopitch roofs of concrete delta tiles meeting at clerestoreys, short tile-capped stacks; kitchens face south,
living rooms east; the entrance court off a short turning from Townside; Turn End behind a carport, entered through a
boarded studio facing the court; HER point SP 73957 08673); John Pardey's revisit in the Architects' Journal / ADC with
the site plan, long section and Turn End's plan and sections (scale bars 20 m and 5 m); Esri aerial imagery; the
OpenStreetMap outlines, ways 1251535962 (Turn End with its carport) and 1251535961 (Middle Turn and The Turn, the pair
on the west side of the entrance court), which match the site plan and the aerial view and are kept as they are.

Published: one storey; the plan arrangement. Measured from the drawings, so estimates: Turn End's bedroom roof about
4.7 m at its high side falling to a 2.4 m eave on the north, the dining roof falling south from about 4.4 m, the
living room's about 4.6 m; carport 2.6 m; studio and workshop range 3.0 m. The two smaller houses are given the same
split monopitch roofs (north half falling north, south half falling south) at like heights; their exact pitches and the
line between the two houses are estimates. Chimneys about 5.3 m.

Frame: `along` runs at bearing 96 (about east, with the houses' walls), from Turn End's south-west corner (the carport);
`out` runs at bearing 186, so negative `out` is north.
"""

BEARING = 96
ORIGIN = (51.7717496, -0.9296595)   # Turn End's south-west corner, OSM node


def draw(h):
    s = h.site(BEARING, *ORIGIN)
    part = h.part
    N, S, W = (BEARING + 270) % 360, (BEARING + 90) % 360, (BEARING + 180) % 360   # falling north, south, west

    def mono(ring, top, eave, falls, base=0):
        return [[s.ring(ring)], base, top, round(top - eave, 2), 'skillion', falls, 0]

    p = []
    # --- Turn End -----------------------------------------------------------------------------------------------
    p.append(part(s.box(0.0, 5.2, -8.2, 0.0), 0, 2.6))                     # carport on the entrance court
    p.append(part(s.box(5.2, 9.2, -14.9, 0.0), 0, 3.0))                    # studio, lobby and workshop range
    p.append(mono([(9.2, -12.9), (13.8, -12.9), (13.8, -14.4), (16.6, -14.4), (16.6, -5.7), (9.2, -5.7)],
                  4.4, 2.6, S))                                            # kitchen and dining, falling south
    p.append(part(s.box(9.8, 13.8, -14.9, -12.9), 0, 3.0))                 # bathroom and landing
    p.append(mono([(16.6, -14.3), (20.6, -14.3), (20.6, -8.0), (16.6, -8.0)], 4.7, 2.4, N))  # bedrooms, falling north
    p.append(mono([(16.6, -8.0), (20.6, -8.0), (20.5, 0.8), (16.6, 0.8)], 4.6, 3.0, W))       # living room, rising east
    p.append(part(s.box(9.2, 16.6, 0.5, 0.8), 0, 2.0))                     # courtyard wall closing the south side
    p.append(part(s.box(16.0, 16.7, -6.2, -5.5), 0, 5.3))                  # stacks
    p.append(part(s.box(12.6, 13.2, -10.4, -9.8), 0, 5.1))

    # --- The Turn (west) and Middle Turn (east), the pair west of the entrance court -------------------------------
    # their dividing line, near along -1.6, is an estimate
    tw_n = [(-7.9, -26.5), (-1.6, -26.55), (-1.6, -19.5), (-10.6, -19.5), (-10.6, -21.5), (-7.8, -21.6)]
    tw_s = [(-10.6, -19.5), (-1.6, -19.5), (-1.7, -11.6), (-5.4, -11.6), (-5.5, -15.8), (-10.5, -15.7)]
    mt_n = [(-1.6, -26.55), (-1.5, -24.0), (7.2, -24.1), (7.2, -19.5), (-1.6, -19.5)]
    mt_s = [(-1.6, -19.5), (7.2, -19.5), (7.3, -19.0), (3.6, -18.9), (3.7, -14.8), (-1.8, -14.7)]
    p.append(mono(tw_n, 4.5, 2.4, N))
    p.append(mono(tw_s, 4.0, 2.4, S))
    p.append(mono(mt_n, 4.5, 2.4, N))
    p.append(mono(mt_s, 4.0, 2.4, S))
    p.append(part(s.box(-6.4, -5.8, -20.0, -19.4), 0, 5.2))                # stacks
    p.append(part(s.box(2.6, 3.2, -20.0, -19.4), 0, 5.2))

    outline = [
        s.ring([(20.5, 0.8), (20.6, -14.3), (13.8, -14.4), (13.8, -12.9), (9.8, -12.9), (9.8, -14.9), (5.2, -14.9),
                (5.2, -8.1), (0.0, -8.2), (0.0, 0.0), (9.2, 0.0), (9.2, 0.8)]),
        s.ring([(-7.9, -26.5), (-1.5, -26.6), (-1.5, -24.0), (7.2, -24.1), (7.3, -19.0), (3.6, -18.9), (3.7, -14.8),
                (-1.8, -14.7), (-1.7, -11.6), (-5.4, -11.6), (-5.5, -15.8), (-10.5, -15.7), (-10.6, -21.5),
                (-7.8, -21.6)]),
    ]

    # Its mark: seen from the garden, white monopitch end walls rising over low tiled roofs, a short stack.
    g = ['...........',
         '.........#.',
         '.#......###',
         '.##....####',
         '.###..#####',
         '.####.#####',
         '###########',
         '###########',
         '...........']
    return {'o': outline, 'p': p, 'v': 6, 'g': g}
