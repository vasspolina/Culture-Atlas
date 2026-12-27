"""The Hunterian Art Gallery and Mackintosh House, Hillhead Street, University of Glasgow (William Whitfield and Partners,
built 1973-78, opened 1980-81; Historic Environment Scotland's listing papers, LB52689).

The Hunterian has two homes. Its museum is a set of rooms inside the university's main (Gilbert Scott) building and has no
building of its own, so it is not drawn. The gallery is its own building against the University Library, and the listing map
gives its exact limits: OpenStreetMap maps it as part of the library's outline, which is cut here where the listing cuts it.

Measured: plan from that outline and the listing map; every height from the Scottish Government's open lidar surface model
(phase 5, 50 cm grid), above the lane at the west end (36.3 + 5.5 m); Hillhead Street is about 3 m higher. The rooflights'
rows are the lidar's. Estimated, from photographs: the house front's bay and the sloping cobbled base.
`along` runs up Hillhead Street (bearing 13.2) from the Mackintosh House, `out` runs east, towards the street.
"""


def draw(h):
    s = h.site(13.2, 55.8730, -4.2888)
    b, part = s.box, h.part
    p = [
        # The gallery wing, its lower west end, the bays along the lane and the sculpture court.
        part(b(-9.0, 7.5, -53.0, -10.2), 0, 9.1),
        part(b(-6.2, 7.5, -64.2, -53.0), 0, 7.8),
        part(b(-8.7, -4.0, -57.4, -53.4), 0, 11.4),
        part(b(-10.4, -9.0, -37.3, -30.2), 0, 9.2),
        part(b(-12.7, -9.0, -22.9, -15.9), 0, 10.4),
        part(b(7.5, 14.4, -45.6, -38.0), 0, 10.6),
        part(b(7.5, 9.6, -38.0, -10.2), 0, 9.2),
        part(b(9.6, 12.0, -16.5, -10.2), 0, 9.2),
        # The front range by the street, its parapets, and the turret behind it.
        part(b(-7.0, 15.0, -10.2, -0.7), 0, 11.8),
        part(b(7.0, 20.0, -4.0, 4.0), 0, 11.8),
        part(b(-7.0, 15.0, -10.2, -9.6), 11.8, 12.8),
        part(b(-7.0, 7.0, -1.3, -0.7), 11.8, 12.8),
        part(b(7.0, 20.0, 3.4, 4.0), 11.8, 12.8),
        part(b(10.4, 14.4, -9.6, -6.2), 11.8, 15.2),
        # The round stair tower.
        part(s.circle(3.0, -3.0, 3.3, 28), 0, 19.4),
        # The Mackintosh House: a tall block with the old house's front and bay set in it, high over the street.
        part(b(-14.4, -6.9, -8.9, 0.9), 0, 18.6),
        part(b(-14.4, -13.8, -8.9, 0.9), 18.6, 19.4),
        part(b(-7.5, -6.9, -8.9, 0.9), 18.6, 19.4),
        part(b(-14.4, -6.9, -8.9, -8.3), 18.6, 19.4),
        part(b(-14.4, -6.9, 0.3, 0.9), 18.6, 19.4),
        part(s.ring([(-10.9, 0.9), (-10.2, 1.9), (-8.4, 1.9), (-7.7, 0.9)]), 4.2, 12.6),
        # The cobbled slope it stands on.
        part(b(-16.6, -6.9, -10.5, 3.4), 0, 1.2),
        part(b(-15.5, -6.9, -9.6, 2.2), 1.2, 2.5),
    ]
    # The rooflights: nine rows, in three runs.
    for i in range(9):
        a = -8.7 + i * 1.86
        for o0, o1 in ((-51.6, -45.4), (-44.6, -24.4), (-23.6, -11.2)):
            p.append(part(b(a, a + 1.25, o0, o1), 9.1, 10.6))
    outline = s.ring([(20.0, 4.0), (7.1, 4.0), (7.2, -0.7), (-6.8, -0.6), (-6.8, 0.9), (-14.4, 0.9), (-14.4, -8.9), (-8.8, -8.9), (-8.8, -15.9),
                      (-12.7, -15.9), (-12.6, -22.9), (-9.4, -22.9), (-9.3, -30.2), (-10.4, -30.2), (-10.4, -37.3), (-9.1, -37.3), (-9.1, -44.3),
                      (-8.7, -57.4), (-6.2, -57.4), (-6.2, -62.3), (-4.3, -64.3), (6.7, -64.1), (7.5, -63.2), (7.5, -45.6), (14.4, -45.6),
                      (14.4, -38.0), (9.6, -38.0), (9.6, -16.5), (12.0, -16.5), (12.0, -10.2), (15.0, -10.2), (15.0, -4.0), (20.0, -4.0)])
    # The house front high in its concrete block, with its door in mid-air, and the round tower beside it.
    mark = ['######.....',
            '######.###.',
            '#.#.##.###.',
            '######.###.',
            '##.#.#.###.',
            '##.#.######',
            '######.####',
            '#.##.######',
            '#.##.######',
            '###########']
    return {'o': [outline], 'p': p, 'v': 318, 'g': mark}
