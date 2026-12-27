"""National Wool Museum, Dre-fach Felindre: the Cambrian Mills, put up from 1902. Two parallel mill blocks of rubble stone,
the southern one L-shaped, with a glass roof over the lane between them; the long weaving shed across the yard; the small
store called Ty Pen Pownd; and the rendered office building by the road.

Sources: the Welsh Government's 1 m lidar surface model; Cadw's list descriptions, nos. 22104 to 22107 (what each building
is, bays, storeys); OpenStreetMap's outlines; the photograph of the west gables on Wikimedia Commons (Welsh National Wool
Museum.jpg), views of the yard and water wheel on Waymarking and of the glazed lane on British Listed Buildings; Esri.
Measured: plan and heights, from the lidar. South block eaves 5.9 m, ridge 10.4 m; north block 6.1 and 9.4 m; glass roof
7.2 m; weaving shed 3.2 and 6.8 m, all above the yard. The two buildings to the south-east stand on ground 2 to 3 m higher
and are drawn from their own ground: store 5.9 m, office 9.2 m. Estimated: the steel flue, the brick lean-to at the west
end, the loading gable, the water wheel's size and the entrance canopy. No photograph of the office was seen.
`along` runs down the mill from its west gables to the south-east (bearing 127.8); `out` runs south-west across the yard.
"""


def draw(h):
    s = h.site(127.8)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)
    SW, SE = 217.8, 127.8                                          # the way a slope falls
    box(-28.2, 6.0, 24.0, 34.1, 0, 10.4, 4.5, 'gabled', SW)        # the south block
    box(-6.0, 16.2, 24.0, 34.1, 0, 10.4, 4.5, 'hipped')            # its corner, hipped into the short arm of the L
    box(3.0, 16.2, 12.5, 29.0, 0, 9.8, 4.6, 'gabled', SE)          # the short arm
    box(-36.2, -2.6, 8.0, 18.8, 0, 9.4, 3.3, 'gabled', SW)         # the north block
    box(-28.2, 3.0, 18.8, 24.0, 0, 6.7)                            # the lane between them
    box(-27.0, -1.5, 19.4, 23.4, 6.7, 7.4, 0.6, 'gabled', SW)      # and its glass roof
    box(-2.6, 3.0, 11.0, 18.8, 0, 5.4)
    box(-31.0, -28.2, 18.8, 24.4, 0, 6.1)                          # brick infill between the west gables
    box(-31.4, -28.2, 24.4, 29.6, 0, 3.9, 1.6, 'skillion', 37.8)  # the lean-to
    p.append(part(s.circle(-29.6, 25.4, 0.3, 10), 2.5, 11.6))      # the steel flue
    box(-28.2, -27.2, 28.4, 29.8, 9.6, 11.3)                       # chimneys on the west gables
    box(-36.2, -35.2, 12.8, 14.0, 8.6, 10.2)
    box(-6.5, -4.1, 30.2, 34.5, 5.6, 8.9, 1.2, 'gabled', SE)       # the gable over the loading door
    for r, z0, z1 in ((1.3, 0, 0.5), (2.1, 0.5, 1.4), (2.3, 1.4, 2.8), (2.1, 2.8, 3.7), (1.3, 3.7, 4.2)):
        box(7.6 - r, 7.6 + r, 34.6, 35.6, z0, z1)                  # the water wheel, in steps
    box(-28.4, 2.8, 39.4, 50.6, 0, 6.8, 3.6, 'gabled', SW)         # the weaving shed
    box(-27.6, -24.6, 50.6, 52.8, 2.6, 3.6, 0.9, 'hipped')         # the canopy at its door
    for a in (-27.4, -24.8):
        box(a - 0.12, a + 0.12, 52.4, 52.7, 0, 2.6)
    box(9.8, 19.4, 36.2, 44.2, 0, 5.9, 2.1, 'gabled', SW)          # Ty Pen Pownd
    # the office building, on its own line beside the road
    f = h.site(113.3, h.pin[0] - 58.7 / 111320, h.pin[1] - 2.3 / 68500.0)
    q = part(f.box(-7.7, 7.7, -4.5, 4.5), 0, 9.2, 3.2, 'gabled')
    q[5] = 203.3
    p.append(q)
    for a in (-7.1, 7.1):
        p.append(part(f.box(a - 0.5, a + 0.5, -0.9, 0.9), 8.0, 10.4))
    mill = [(-36.2, 8.0), (-2.6, 8.0), (-2.6, 11.0), (3.0, 11.0), (3.0, 12.5), (16.2, 12.5), (16.2, 34.1), (-28.2, 34.1), (-28.2, 29.6), (-31.4, 29.6),
            (-31.4, 24.4), (-31.0, 24.4), (-31.0, 18.8), (-36.2, 18.8)]
    mark = ['.......#...',
            '......###..',
            '..#..#####.',
            '.###.######',
            '###########',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#']
    return {'o': [s.ring(mill), s.box(-28.4, 2.8, 39.4, 50.6), s.box(9.8, 19.4, 36.2, 44.2), f.box(-7.7, 7.7, -4.5, 4.5)], 'p': p, 'v': 80, 'g': mark}
