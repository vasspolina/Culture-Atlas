"""McMichael Canadian Art Collection, 10365 Islington Avenue, Kleinburg, Vaughan, Ontario (begun as the log and fieldstone
house of Signe and Robert McMichael; architect Leo Venchiarutti: Wikipedia). A chain of low halls of squared logs and fieldstone
under broad shingled gables, bent along the edge of the Humber valley: the long entrance hall with its open porch on stone
piers, a zigzag of galleries round a small court, and a north wing set across the end.

Drawn as it stood when it closed on 26 July 2026 (the museum's notice); the rebuilding by Hariri Pontarini
Architects, due to end in 2029, is not drawn.

Sources: OpenStreetMap way 282720068 (outline); Natural Resources Canada's open lidar (HRDEM, Toronto region flight of May
2023, 1 m), from which the ridges, slopes and eaves are read; the Esri aerial; a Flickr photograph of the gable end with
its stone chimney and the museum's own photograph of the porch.

Measured (lidar): ridges, slopes, the cross gables. Estimated: the porch piers, the chimney's thickness, the eaves where
trees hang over the roof (the west side of the middle galleries). Heights are counted from the terrace at the entrance;
on the valley side the ground drops up to 7 m more and the walls go down with it, which is not drawn.

Frame: h.site(27) at the point below: `along` runs north-north-east with the entrance hall, `out` runs east-south-east
toward the valley, in metres.
"""

LAT, LON = 43.8434, -79.6165
B = 27


def draw(h):
    s = h.site(B, LAT, LON)
    p = []

    def slope(pts, eave, top, down):
        """One slope of a roof, with the walls under it; `down` is where it falls, in degrees from `along` toward `out`."""
        p.append([[s.ring(pts)], 0, top, round(top - eave, 2), 'skillion', (B + down) % 360, 0])

    def gable(pts, eave, top):
        p.append(h.part(s.ring(pts), 0, top, round(top - eave, 2), 'gabled'))

    # The entrance hall: ridge at 8.8 m, the west slope to a low eave, the east slope toward the valley.
    slope([(-76, 2), (-14, 2), (-11.6, -7.1), (-14, -9), (-30, -9), (-56.8, -8.8), (-76, -8.8)], 3.8, 8.8, 270)
    slope([(-76, 2), (-18, 2), (-18, 5), (-26, 11), (-28.6, 12.6), (-76, 12.6)], 3.9, 8.8, 90)
    # Two cross gables on the valley side.
    gable([(-55, 4), (-43, 4), (-43, 17), (-55, 17)], 4.6, 6.0)
    gable([(-39, 4), (-30.5, 4), (-30.5, 16.5), (-39, 16.5)], 5.0, 6.6)
    # The entrance gable and its open porch.
    gable([(-74.5, 2), (-61.5, 2), (-61.5, -9), (-74.5, -9)], 4.6, 8.8)
    p.append(h.part(s.ring([(-74.5, -9), (-61.5, -9), (-61.5, -14.3), (-74.5, -14.3)]), 4.2, 8.8, 4.2, 'gabled'))
    for a in (-73.6, -69.8, -66.2, -62.6):
        p.append(h.part(s.box(a - .6, a + .6, -13.8, -12.6), 0, 4.6))
    # The stone chimney on the south gable end.
    p.append(h.part(s.box(-77.4, -76, 1.8, 4.6), 0, 10.2))

    # The middle galleries, turned 45 degrees: two arms round the court, and the block that runs back to the west.
    def diag(c0, c1, d0, d1):
        """A box in the turned frame: c = along + out, d = along - out."""
        return [((c + d) / 2, (c - d) / 2) for c, d in ((c0, d0), (c1, d0), (c1, d1), (c0, d1))]
    slope(diag(-16.5, -6.4, -11.5, 20.5), 4.5, 8.3, 45)
    slope(diag(-26, -16.5, 4, 20.5), 5.5, 8.3, 225)
    slope(diag(-18.7, -16.5, -11.5, 4), 7.7, 8.3, 225)
    slope(diag(-16.5, 20, 10.5, 20.5), 5.0, 9.0, 135)
    slope(diag(-19, 20, 20.5, 33), 5.5, 9.0, 315)
    slope(diag(12.5, 20, 2, 45), 6.4, 9.5, 225)
    slope(diag(20, 28, 2, 45), 6.4, 9.5, 45)

    # The gallery that joins them to the north wing, with a cross gable on the valley side.
    slope([(21, 1), (61, 1), (61, -0.5), (38, -2.8), (24, -2.8)], 8.2, 9.5, 270)
    slope([(21, 1), (61, 1), (61, 11), (35.8, 11), (19, 11)], 5.2, 9.5, 90)
    gable([(46.5, 1), (58, 1), (58, 13.2), (46.5, 13.2)], 6.2, 9.4)

    # The north wing across the end: ridge 9.3 m, a short west slope and a long east one, a cross gable at each end.
    slope([(65, -35.8), (65, 11), (60.2, 11), (60.8, -35.8)], 6.6, 9.3, 180)
    slope([(65, -35.8), (77, -35), (79, -2.6), (74, 11), (65, 11)], 4.0, 9.3, 0)
    gable([(65, -35.8), (83, -34.6), (82.8, -26), (65, -27.2)], 5.6, 8.3)
    gable([(65, -3.2), (81.4, -2.4), (81, 4.7), (65, 4)], 5.6, 8.0)

    o = [s.ring([(-77.4, -8.8), (-74.5, -8.8), (-74.5, -14.3), (-61.5, -14.3), (-61.5, -8.8), (-14, -9), (-11.6, -7.1),
                 (-6.3, -11.7), (-11, -15), (-3.5, -22.5), (0.5, -19.5), (7, -26), (16.4, -16.9), (21, -12.5),
                 (28.8, -16.2), (36.5, -8.5), (37.8, -2.8), (60.1, -0.5), (60.8, -35.8), (83, -34.6), (82.8, -26),
                 (78, -26), (79, -2.6), (81.4, -2.4), (81, 4.7), (76.5, 4.7), (74, 11), (58, 11), (58, 13.2), (46.5, 13.2), (46.5, 11),
                 (15, 13), (7.3, 5.3), (14.5, 2.6), (2.2, -8.4), (-6.8, 0.5), (-8.9, 2.5), (-18, 5), (-26, 11),
                 (-30.5, 12.6), (-30.5, 16.5), (-39, 16.5), (-39, 12.6), (-43, 12.6), (-43, 17), (-55, 17), (-55, 12.6), (-77.4, 12.6)])]
    # Its mark: the log gable end with its stone chimney.
    mark = ['.....##....',
            '....####...',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.....##....',
            '###########',
            '.....##....',
            '###########']
    # From the entrance side, to the south-west, looking along the chain of roofs.
    return {'o': o, 'p': p, 'v': 60, 'g': mark}
