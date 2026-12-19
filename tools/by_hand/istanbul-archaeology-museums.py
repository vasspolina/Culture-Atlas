"""Istanbul Archaeology Museums, Osman Hamdi Bey Yokuşu, Gülhane (main building Alexandre Vallaury, opened 13 June 1891,
north and south wings 1903 and 1907; annex 1983-1991; the Tiled Kiosk 1472; the Museum of the Ancient Orient,
Vallaury, 1883).

The record is the museum complex (OpenStreetMap's museum area "İstanbul Arkeoloji Müzeleri", Wikidata Q636978), whose
three buildings stand round the garden the pin falls in; all three are drawn. Sources: OpenStreetMap's footprints of
the main building (way 319020883), the Tiled Kiosk (103339339) and the Ancient Orient museum (103339340), which match
Esri satellite imagery to within a metre or two; that imagery (hipped red tile roofs on a U-shaped main building, two
gabled cross-roofs over the porticoes on its garden face, a flat annex with rows of round skylights behind it, the
kiosk's flat roof and small central dome); and photographs from the garden of the main building's four-column
pedimented portico (Wikimedia Commons, "İstanbul Arkeoloji Müzesi Binası (1).jpg" and "(2).jpg"). Dates are published;
every height is estimated from the photographs (a person on the portico steps for scale): eaves of the main range about
14 m, portico columns about 10.5 m on a 2 m stair, pediment peak about 18 m; the kiosk and the Ancient Orient museum
are estimates from their storeys. Plan positions and sizes are OpenStreetMap's.

`along` runs north-north-east up the main building's long range (bearing 34) from the pin; `out` runs east-south-east,
away from the garden: the range's garden face is at out = 17, its back at out = 29, the annex reaches out = 57.
"""


def draw(h):
    s = h.site(34)
    part = h.part
    p = []
    # The long range between the wings: two storeys under a low hipped tile roof.
    p.append(part(s.box(-65.5, 67.7, 17.0, 29.0), 0, 17.0, 3.0, 'hipped'))
    # The wings of 1903 (north) and 1907 (south), running out into the garden.
    p.append(part(s.box(67.7, 90.0, -31.3, 29.0), 0, 17.0, 3.0, 'hipped'))
    p.append(part(s.box(-90.1, -65.5, -18.2, 28.4), 0, 17.0, 3.0, 'hipped'))
    # The two porticoes on the garden face: a stair, four columns and a pediment whose roof runs back across the range.
    for a0, a1 in ((-31.4, -21.2), (21.8, 32.1)):
        p.append(part(s.box(a0, a1, 12.7, 17.0), 0, 2.0))
        for i in range(4):
            p.append(part(s.circle(a0 + 1.0 + i * (a1 - a0 - 2.0) / 3, 13.6, 0.6, 12), 2.0, 12.6))
        p.append(part(s.box(a0, a1, 12.7, 29.5), 12.6, 18.2, 3.6, 'gabled'))
    # Behind the range: the flat-roofed annex with its skylights, a lower terrace block and the stair block at the south end.
    p.append(part(s.box(-77.4, 24.6, 29.0, 50.7), 0, 12.5))
    p.append(part(s.box(-77.4, -16.1, 50.7, 56.7), 0, 8.0))
    p.append(part(s.box(-88.0, -77.4, 28.4, 56.8), 0, 10.5))
    # The Tiled Kiosk across the garden: a stone pavilion with a flat roof, a small central dome and its porch to the museum.
    kiosk = [[28.9813014, 41.0118177], [28.9809598, 41.0119914], [28.9810376, 41.0120785], [28.9810105, 41.0121061],
             [28.9810247, 41.0121385], [28.9810595, 41.012154], [28.9811061, 41.0121382], [28.9811855, 41.012227],
             [28.9815167, 41.0120586], [28.9813014, 41.0118177]]
    p.append(part(s.box(10.0, 42.3, -43.2, -12.6), 0, 9.5))
    p.append(part(s.box(10.0, 42.3, -12.6, -8.6), 0, 6.0))
    p.append(part(s.circle(26.0, -27.0, 4.6, 24), 9.5, 14.5, 4.6, 'dome'))
    # The Museum of the Ancient Orient by the gate: two storeys under a hipped tile roof.
    orient = [[28.9804597, 41.0116569], [28.980693, 41.0115327], [28.9805375, 41.0113664], [28.9804421, 41.0112644],
              [28.9803156, 41.011129], [28.9801116, 41.0112376], [28.9804331, 41.0115814], [28.9804037, 41.0115971],
              [28.9804597, 41.0116569]]
    p.append(part(s.box(-99.6, -44.6, -55.6, -33.4), 0, 14.5, 3.5, 'hipped'))
    # The ground the main building covers, as OpenStreetMap outlines it.
    main = [[28.9817415, 41.0117091], [28.981819, 41.0116693], [28.9818455, 41.0116986], [28.981985, 41.0116268],
            [28.981713, 41.0113258], [28.9817737, 41.0112946], [28.9813628, 41.0108398], [28.9813037, 41.0108702],
            [28.9812543, 41.0108156], [28.9813171, 41.0107833], [28.981295, 41.0107588], [28.9810853, 41.0108666],
            [28.9811366, 41.0109234], [28.9810665, 41.0109595], [28.9809997, 41.0108852], [28.9805403, 41.0111207],
            [28.9805986, 41.0111854], [28.9807046, 41.0113032], [28.9810507, 41.0111258], [28.98128, 41.0113804],
            [28.9812363, 41.0114029], [28.9812704, 41.0114408], [28.9813045, 41.0114787], [28.9813452, 41.0114579],
            [28.981633, 41.0117775], [28.9815966, 41.0117962], [28.9816653, 41.0118724], [28.9816986, 41.0118554],
            [28.9819356, 41.0121186], [28.9814617, 41.0123616], [28.9816114, 41.0125279], [28.9822047, 41.0122237],
            [28.9817415, 41.0117091]]
    # Its mark: the pedimented portico between the long two-storey wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    # Seen from the garden, as in the photographs: the camera looks east-south-east at the portico front.
    return {'o': [main, kiosk, orient], 'p': p, 'v': 124, 'g': mark}
