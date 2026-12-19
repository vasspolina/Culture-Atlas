"""Museum Würth, in the Würth administration building ("Gebäude A"), Reinhold-Würth-Straße 15, Künzelsau-Gaisbach
(Siegfried Müller and Maja Djordjevic-Müller, 1989-1991; the museum is built into the offices).

The ground is OpenStreetMap's outline of building A (way 58673456), which fits the roofs on Esri's aerial imagery; the
museum's own node lies inside it, on the stone north wing. The massing is read from that imagery and from three
photographs on Wikimedia Commons: "Museum Würth 2023-07 a.jpg" (from the sculpture court, looking east-northeast),
"IMGP1532 Würth Künzelsau Skulptur.JPG" (along the glazed bar to its stone north tower) and "Landappbw 175387 1819
Museum Würth Künzelsau-Gaisbach.jpg" (the museum entrance in the stone wing's corner). What they show: a long glazed
office bar of two storeys carried on columns over the court, a stone stair tower at its north end and a round stone
tower where it meets the court; a stone-clad wing of two storeys with blue window frames along the court's south side
(the museum's entrance is in its west corner), a block with rows of roof lights at its west end and a lower block
beyond; behind them a taller wing whose shadow on the aerial falls across the stone wing's roof; low wings east and
south-east of the bar. No heights are published: all are estimates from storey counts and shadows (stone wings
9-10.5 m, the bar's underside 8.5 m and top 16.5 m, the south wing 16.5 m, the towers 19-20 m). The 44 m tower in a
2021 competition for the site is not drawn: nothing on the imagery or the map shows it built.
Two grids meet here, as on the site: `along` runs east-northeast along the stone wing and the court (bearing 66.8),
`out` runs south-southeast down the glazed bar; the long south wing follows a second frame turned 6.2 degrees (73).
"""


def draw(h):
    s = h.site(66.8)          # the court, the stone wings and the glazed bar
    t = h.site(73.0)          # the long south wing
    part = h.part
    p = []
    # The west end: a lower stone block, then the block with rows of roof lights over the galleries.
    p.append(part(s.ring([(-25.5, -14.8), (-44.7, -15.0), (-44.9, 8.0), (-47.6, 7.2), (-48.9, 14.2), (-36.3, 16.6),
                          (-25.5, 17.5)]), 0, 9.0))
    p.append(part(s.box(-25.5, -9.2, -22.4, 13.0), 0, 10.5))
    for a in (-22.0, -17.4, -12.8):
        p.append(part(s.box(a - 0.7, a + 0.7, -20.5, 11.0), 10.5, 11.8, 1.3, 'gabled'))
    # The stone wing on the court, two storeys, running to the round tower; a strip of glass along the tall wing behind.
    p.append(part(s.ring([(-9.2, -4.5), (47.5, -4.2), (47.5, 19.8), (-9.2, 13.9)]), 0, 9.5))
    p.append(part(t.box(-12.0, 46.0, 12.0, 15.0), 9.5, 11.5))
    # The long south wing, the tallest of the low wings.
    p.append(part(t.ring([(-34.6, 15.0), (48.3, 15.0), (49.7, 27.1), (-34.6, 27.2)]), 0, 16.5))
    # The glazed bar: a stone stair tower at its north end, two glazed storeys on columns over the court,
    # a recessed glazed ground floor under its middle, and solid where it crosses the wings.
    p.append(part(s.box(47.4, 59.0, -55.1, -48.0), 0, 20.0))
    p.append(part(s.box(47.5, 58.9, -48.0, 47.0), 8.5, 16.5))
    p.append(part(s.box(47.5, 58.9, -4.2, 47.0), 0, 8.5))
    p.append(part(s.box(51.5, 58.9, -29.3, -4.2), 0, 8.5))
    for o in (-45.0, -37.5, -30.0, -22.5, -15.0, -7.5):
        p.append(part(s.box(47.8, 48.6, o - 0.4, o + 0.4), 0, 8.5))
    for o in (-45.0, -37.5):
        p.append(part(s.box(57.8, 58.6, o - 0.4, o + 0.4), 0, 8.5))
    # The round stone tower in the corner of the court, a storey above the bar.
    p.append(part(s.circle(45.5, -6.5, 4.0, 24), 0, 19.0))
    # The low wings east and south-east of the bar.
    p.append(part(s.box(59.5, 70.6, -29.0, 37.5), 0, 8.0))
    p.append(part(s.box(50.8, 82.3, 37.5, 53.7), 0, 8.0))
    # The ground the building covers: OpenStreetMap's outline of building A.
    o = [[9.6809956, 49.2585259], [9.6810366, 49.2584621], [9.680793, 49.2583955], [9.680915, 49.2582054],
         [9.6808772, 49.2582022], [9.6808988, 49.2581401], [9.6810705, 49.2581646], [9.6810936, 49.2581054],
         [9.6813708, 49.2581608], [9.6814154, 49.2581698], [9.6820085, 49.2582875], [9.6820444, 49.258295],
         [9.6822038, 49.258328], [9.6822814, 49.2582078], [9.6823376, 49.2582233], [9.682374, 49.2581668],
         [9.6827764, 49.2582788], [9.6827115, 49.2583626], [9.6826852, 49.2583519], [9.6826664, 49.2583817],
         [9.682435, 49.2583421], [9.6821783, 49.2589156], [9.6820339, 49.2588829], [9.6819249, 49.259039],
         [9.6818866, 49.2590939], [9.6817485, 49.2590532], [9.6817836, 49.2589972], [9.6820182, 49.2586332],
         [9.6813768, 49.2584529], [9.6812972, 49.258436], [9.6812031, 49.2585827]]
    # Its mark: the view from the court, the glazed bar on its columns and the round tower over the stone wing.
    mark = ['.......##..',
            '#######.##.',
            '#######.##.',
            '#######.##.',
            '.#...#..##.',
            '.#...#.####',
            '.#...#.####',
            '###########']
    # Seen from the sculpture court, as in the photographs: the camera looks east-northeast at the bar and tower.
    return {'o': [o + [o[0]]], 'p': p, 'v': 67, 'g': mark}
