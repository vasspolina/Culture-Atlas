"""Casa Nacional de Moneda, Calle Ayacucho, Potosí: the second royal mint, a fortress-like block of courts and vaults.

Built between the 1750s and 1773 (Wikipedia and History Hit give 1753, El País Bolivia 1759). Drawn from OpenStreetMap's
outline, its four courts and its middle vaulted block; a satellite view (Esri World Imagery), which gives the run of the
vaults and roofs; an aerial photograph from the north in The Art Newspaper, 26 August 2026 (the row of tiled barrel vaults
with their white lanterns and the white cone over the furnace room); and photographs of the front and the courts (Flickr;
the museum's own site). No height is published: they are estimated from the people standing at the portal and from the
doors, about 10 m to the eaves of the front, 9 m to the crown of the vaults, 19 m to the top of the cone's lantern.
The lie of the vaults is read off the satellite view and is good to a metre or two.
`along` runs east with the front on Calle Ayacucho, `out` runs south to that street; the origin is the record's pin.
"""


def draw(h):
    s = h.site(87.5)
    p = []

    def add(box, base, top, roof=0, shape=''):
        p.append(h.part(s.box(*box), base, top, roof, shape))

    # The front block on Calle Ayacucho: two storeys and an open attic gallery, round the first court and two narrow ones.
    add((-33.8, 21.6, 57.1, 71.5), 0, 13.2, 3.2, 'gabled')
    add((-3.7 - 7.5, -3.7 + 2.5, 70.6, 72.3), 0, 11.2, 1.8, 'gabled')     # the carved stone portal
    add((-34.0, -29.3, 28, 57.1), 0, 10.6, 1.6, 'gabled')
    add((14.1, 21.4, 28, 57.1), 0, 10.6, 1.8, 'gabled')
    add((-23.7, -13.6, 44, 57.1), 0, 11.0, 2.4, 'gabled')
    add((-2.3, 7.7, 44, 57.1), 0, 11.0, 2.4, 'gabled')
    # Between the first court and the second.
    add((-29.3, 14.1, 27.4, 43.5), 0, 12.6, 3.4, 'gabled')
    # The second court: galleried ranges on both sides, and the long wings to the streets behind them.
    add((-27.6, -20.0, 3.9, 27.4), 0, 10.8, 2.4, 'gabled')
    add((5.2, 13.2, 3.9, 27.4), 0, 10.8, 2.4, 'gabled')
    add((-34.2, -27.6, -18, 28), 0, 9.6, 1.9, 'gabled')
    add((13.2, 21.0, -18.5, 28), 0, 9.6, 2.0, 'gabled')
    # The great hall north of the second court, under one wide tiled roof.
    add((-20.9, 10.5, -18.1, 3.9), 0, 13.4, 4.6, 'gabled')
    # The middle row of vaults, their ends built up in rough stone.
    for a0, a1, top in ((-20.9, -13.8, 9.0), (-13.8, -6.8, 9.2), (-6.8, 3.2, 10.2), (3.2, 11.8, 9.6)):
        add((a0, a1, -37.0, -21.6), 0, top, round((a1 - a0) * 0.36, 1), 'round')
    # The vaulted wings to the two side streets.
    add((-34.0, -25.0, -40.9, -18), 0, 9.0, 3.2, 'round')
    add((11.8, 20.7, -65.9, -18.5), 0, 9.0, 3.2, 'round')
    # The north row on Calle Bolívar: five vaults side by side.
    for a0, a1, top in ((-33.8, -25.6, 9.2), (-25.6, -16.2, 9.6), (-16.2, -8.8, 8.8), (-8.8, 2.0, 9.4), (2.0, 8.7, 8.8)):
        add((a0, a1, -66.0, -44.6), 0, top, round((a1 - a0) * 0.36, 1), 'round')
    # The furnace room: a square block at the street, a low drum, a white cone and its lantern.
    ca, co = -3.4, -61.2
    add((ca - 5.4, ca + 5.4, -66.3, -56), 0, 9.6)
    p.append(h.part(s.circle(ca, co, 5.0, 24), 9.6, 11.2))
    for z0, z1, r in ((11.2, 12.4, 4.7), (12.4, 13.6, 3.9), (13.6, 14.8, 3.0), (14.8, 16.0, 2.1)):
        p.append(h.part(s.circle(ca, co, r, 24), z0, z1))
    p.append(h.part(s.circle(ca, co, 1.3, 8), 16.0, 18.9, 1.0, 'dome'))
    # White lanterns on the crowns of the vaults.
    for a, o, z in ((16.2, -62, 9.0), (16.2, -53.5, 9.0), (16.2, -45, 9.0), (16.2, -36, 9.0), (-20.9, -59, 9.6), (-29.7, -60, 9.2),
                    (-29.7, -49, 9.2), (-29.5, -36, 9.0), (-10.3, -31, 9.2), (7.5, -32, 9.6)):
        p.append(h.part(s.circle(a, o, 1.1, 8), z - 0.4, z + 1.7, 0.7, 'dome'))

    outline = s.ring([(-36.5, 71.4), (-34.0, -41.1), (-33.7, -66.2), (20.7, -65.9), (21.7, 71.6)])
    # Its mark: the white cone and lantern over a row of vaults.
    mark = ['.....#.....',
            '....###....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#######..',
            '.#.#####.#.',
            '###.###.###',
            '###########',
            '##.##.##.##']
    # Opens from Calle Ayacucho, the carved portal in front and the vaults behind.
    return {'o': [outline], 'p': p, 'v': 357, 'g': mark}
