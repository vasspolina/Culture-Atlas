"""Stift Kremsmuenster, the Benedictine abbey above Kremsmuenster: the long wings round their courts, the church with its two
onion towers, the outer court north of the moat, the school and the Mathematical Tower, the observatory of 1748 to 1758.

Plan and heights are measured from Austria's open lidar (BEV surface and terrain models, 1 m cells, 15 Sept 2024) with
OpenStreetMap's outline; the shapes are checked against photographs from the north-east, of the tower from the field, of
the church front and of the gate. Level 0 is the great court, 383 m above the sea. From there: wing roofs 17 to 24 m,
church nave 25, church towers 56 (their tips are too thin for the lidar and are set at 60, an estimate), observatory 31,
40 and 47, with its turret 49. The abbey's own pages give the observatory 49 to 51 m. The slope under the south wings is
left out: the map is flat. The north-west corner of the outer court lies outside the measured crop and repeats its
neighbours' heights. The fish basins, the garages and the garden pavilion are left out.
`along` runs east-north-east with the long wings (bearing 66), `out` runs south-south-east, towards the river.
"""


def draw(h):
    s = h.site(66, 48.0550, 14.1305)
    b, part, ring = s.box, h.part, s.ring
    p = []

    def wing(r, eave, top, shape='hipped'):
        r = b(*r) if isinstance(r, tuple) else ring(r)
        p.append(part(r, 0, top, top - eave, shape))

    # The abbey: three sides of the great court, the wing between the courts, the east court.
    wing([(-177.0, -44.3), (-142.8, -43.0), (-48.9, -47.4), (-48.3, -30.8), (-107.9, -29.6), (-177.5, -29.0)], 15.5, 22)
    wing([(-177.0, -44.3), (-161.5, -44.0), (-163.9, 37.0), (-163.3, 70.3), (-164.0, 82.0), (-181.2, 80.8), (-179.1, 18.2)], 15.5, 22)
    wing([(-107.9, -44.6), (-92.9, -45.3), (-93.8, 11.5), (-109.3, 10.6)], 16, 22)
    wing([(-93.4, -14.3), (-88.2, -14.0), (-88.5, -5.7), (-93.5, -6.2)], 15, 19)
    wing([(-59.4, -46.9), (-48.9, -47.4), (-46.6, 22.7), (-56.9, 22.7)], 15.5, 20)
    # South of the great court, the two small courts and the wings round them.
    wing([(-179.9, 37.0), (-110.2, 39.1), (-110.0, 42.6), (-96.0, 42.5), (-96.5, 56.0), (-180.4, 53.5)], 16, 22.5)
    wing((-140.0, -122.6, 42, 82), 16, 22.5)
    wing([(-109.0, 42.6), (-95.7, 42.4), (-97.5, 76.4), (-98.5, 87.1), (-109.5, 86.3)], 16.5, 23)
    wing([(-181.0, 70.3), (-97.2, 72.4), (-98.5, 87.1), (-181.2, 80.8)], 15.5, 22)
    # The long south wing: past the third small court, on along the slope, and bent at its east end.
    wing([(-97.0, 61.6), (-49.7, 56.8), (1.0, 50.7), (5.1, 64.7), (-64.0, 72.6), (-97.5, 76.4)], 16, 22)
    wing([(-72.5, 43.0), (-56.0, 45.0), (-55.0, 70.0), (-73.5, 72.0)], 17, 24)
    wing([(0.1, 48.1), (33.0, 37.3), (65.3, 26.7), (69.3, 37.9), (3.4, 57.8)], 12.5, 19.5)
    # The gate pavilion of the great court, a gable across the wing.
    p.append(part(b(-150.5, -138.5, -43.8, -26.0), 0, 27.5))
    p.append(part(b(-148.0, -141.0, -43.8, -26.0), 27.5, 31.0, 3.5, 'gabled'))
    # The church: low aisles, the nave, the transept and the three round ends.
    p.append(part(ring([(-98.0, 16.8), (-65.6, 20.1), (-57.0, 18.0), (-57.0, 46.3), (-72.5, 44.6), (-98.0, 42.4)]), 0, 14.0))
    p.append(part(b(-100.0, -46.0, 23.5, 36.5), 0, 24.5, 6.5, 'gabled'))
    p.append(part(b(-61.0, -51.0, 16.5, 46.5), 0, 24.0, 6.0, 'hipped'))
    for a, o, r in ((-50.0, 26.5, 6.5), (-49.0, 34.8, 7.4), (-51.0, 42.3, 5.8)):
        p.append(part(s.circle(a, o, r, 20), 0, 22.0, 5.0, 'cone'))
    # Its front: the porch, the gable between the towers, the towers.
    p.append(part(b(-114.3, -109.0, 22.0, 31.0), 0, 10.5))
    p.append(part(b(-110.2, -100.0, 24.0, 32.5), 0, 27.0))
    p.append(part(b(-108.5, -101.0, 25.0, 31.5), 27.0, 31.0, 4.0, 'gabled'))
    for o0 in (14.2, 31.8):
        c = o0 + 5.3
        p.append(part(b(-109.8, -99.2, o0, o0 + 10.6), 0, 41.0))
        p.append(part(b(-110.2, -98.8, o0 - 0.4, o0 + 11.0), 41.0, 42.0))
        p.append(part(s.circle(-104.5, c, 4.9, 16), 42.0, 51.0, 9.0, 'onion'))
        p.append(part(s.circle(-104.5, c, 1.7, 12), 50.0, 54.0))
        p.append(part(s.circle(-104.5, c, 2.2, 12), 54.0, 60.0, 6.0, 'onion'))
    # The outer court north of the moat: the east block, the west block, the gatehouse and the walk along the wall.
    wing((-124.3, -110.3, -115.6, -63.6), 10.5, 17)
    wing((-60.5, -46.3, -128.8, -65.2), 10.5, 16)
    wing((-124.3, -46.3, -115.6, -103.6), 11, 16.5)
    wing((-124.3, -46.3, -77.2, -64.3), 11, 15.5)
    wing((-148.4, -132.3, -135.2, -116.0), 14, 21)
    p.append(part(b(-132.3, -60.5, -129.6, -126.6), 0, 6.5))
    for a in (-122.0, -110.5, -90.0, -78.5, -66.0):
        p.append(part(b(a - 2.4, a + 2.4, -127.0, -115.4), 0, 6.5))
    wing((-173.5, -159.0, -116.3, -62.0), 11, 17.5)
    wing((-232.0, -159.0, -116.3, -102.0), 11, 18)
    wing((-232.5, -159.2, -76.0, -61.9), 11, 18.5)
    wing((-232.6, -222.5, -116.0, -19.0), 11, 18)
    p.append(part(b(-182.1, -173.0, -102.2, -76.4), 0, 11.0))
    p.append(part(ring([(-229.7, -113.4), (-197.5, -128.4), (-148.4, -129.8), (-148.4, -116.2), (-229.7, -116.2)]), 0, 7.0))
    # The school, and the low link to the observatory.
    wing([(45.4, -56.1), (65.0, -63.7), (82.4, -19.2), (62.7, -11.6)], 16.5, 21)
    p.append(part(ring([(62.7, -11.6), (82.4, -19.2), (86.5, -4.0), (68.2, 2.5)]), 0, 5.2))
    # The Mathematical Tower: two flanks, the higher middle, the observatory room on top and its turrets.
    p.append(part(ring([(68.2, 1.8), (84.7, -4.5), (94.8, 22.2), (78.0, 28.4)]), 0, 31.5))
    p.append(part(ring([(71.1, 10.3), (69.9, 6.1), (86.5, 0.2), (88.0, 4.0), (90.7, 10.8), (93.3, 17.6), (76.4, 23.8), (75.0, 20.4), (70.6, 15.0)]), 0, 40.0))
    p.append(part(ring([(75.4, 7.6), (87.2, 3.2), (91.3, 14.2), (79.5, 18.6)]), 40.0, 45.0))
    p.append(part(s.circle(83.0, 11.0, 3.2, 16), 45.0, 49.0, 2.5, 'dome'))
    p.append(part(s.circle(89.2, 8.6, 3.0, 12), 0, 45.5, 2.5, 'dome'))

    outline = [ring([(-177.0, -44.3), (-142.8, -43.0), (-48.9, -47.4), (-46.6, 22.7), (-43.7, 26.2), (-41.7, 34.9), (-45.8, 42.5), (-49.2, 47.1), (-49.7, 56.8),
                     (1.0, 50.7), (0.1, 48.1), (33.0, 37.3), (65.3, 26.7), (69.3, 37.9), (3.4, 57.8), (5.1, 64.7), (-64.0, 72.6), (-97.5, 76.4), (-98.5, 87.1),
                     (-181.2, 80.8), (-179.1, 18.2)]),
               ring([(-232.6, -110.8), (-229.7, -113.4), (-197.5, -128.4), (-148.5, -129.8), (-148.4, -135.4), (-132.2, -135.0), (-132.3, -130.7), (-46.1, -128.8),
                     (-46.5, -65.2), (-124.3, -63.5), (-124.2, -115.4), (-158.8, -116.3), (-159.2, -62.1), (-222.3, -61.4), (-222.7, -18.6), (-232.8, -20.1)]),
               ring([(45.4, -56.1), (65.0, -63.7), (82.4, -19.2), (94.8, 22.2), (78.0, 28.4), (68.2, 1.8), (62.7, -11.6)])]
    # From the north-east: the Mathematical Tower on the left, the two onion towers on the right, the long wing between.
    mark = ['.#.....#.#.',
            '###....#.#.',
            '###...#####',
            '###...#####',
            '#.#...#.#.#',
            '###...#####',
            '#.#########',
            '####.#.#.#.',
            '###########']
    return {'o': outline, 'p': p, 'v': 215, 'g': mark}
