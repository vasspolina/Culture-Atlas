"""Arkansas Museum of Fine Arts, Little Rock: older blocks and new galleries joined by one long folded roof (Studio Gang, reopened in
April 2023), which opens as a glazed room on stilts over the north drive and steps down in three fans to the park on the south.

Plan: traced from a photograph taken straight from above after the reopening (the points below are its pixels) and fitted to twelve
corners of the OpenStreetMap outline and to the stage tower in the laser survey; all but two fit within about a metre.
Heights measured: the parts that were kept come from the open USGS laser survey of 2016 (USGS_LPC_AR_Ouachita_B6_2016): the 1937 building
10.3 m, theatre 7.8 m, stage tower 16.5 m, east offices 5.5 m. That survey is older than the new roof, so the roof is read from the
architects' own section (13 m at the north edge, 11.5 m along the middle, 12.9 m, 10.4 m and 7 m at the three southern edges; upper
floor 6.7 m), scaled by the length of the roof. The new galleries, 12.6 m, come from the length of their shadow beside the tower's.
Estimated: the art school on the west (4 m), the low west and south ranges, the link beside the galleries, the depth of the folds.
The slanting V-shaped columns are drawn as upright posts. Heights are above the north drive; the park side lies about 1.3 m lower.

`along` runs roughly east (bearing 95.7), `out` roughly south; zero is 34.738313, -92.266245, inside the building.
"""
import math

K, H = 8.374, 240     # pixels to a metre on the ground, and the height the photograph was in effect taken from
N_EDGE = [(580, 385, 10.8), (628, 363, 13), (683, 375, 11), (740, 362, 13), (795, 373, 11), (848, 362, 13), (888, 405, 10.8), (883, 468, 12.2),
          (890, 500, 11), (880, 548, 11.6)]
N_IN = [(590, 515), (600, 510), (625, 495), (650, 480), (685, 462), (730, 462), (770, 480), (790, 500), (800, 515), (820, 530)]
COURT = [(760, 527), (700, 530), (665, 545), (640, 580), (632, 630)]
S1 = [(478, 900, 11.9), (487, 975, 12.9), (525, 992, 12.1), (560, 1010, 12.9), (597, 1005, 12.1), (632, 1002, 12.9)]
S2 = [(500, 985, 8.4), (453, 1030, 9.2), (462, 1095, 10.4), (482, 1107, 9.4), (502, 1121, 10.4), (550, 1150, 9.4), (600, 1178, 10.4), (632, 1125, 9.4)]
S3 = [(500, 1115, 4.4), (455, 1135, 4.6), (437, 1205, 6.3), (480, 1250, 4.1), (480, 1300, 6.7), (550, 1335, 4.1), (605, 1392, 7), (680, 1350, 4.1),
      (762, 1350, 7), (772, 1275, 4.1), (803, 1222, 6.6), (795, 1175, 5), (700, 1160, 4.4)]


def draw(h):
    s = h.site(95.7, 34.738313, -92.266245)
    p = []

    def q(x, y, z):
        k = K * (1 + z / H)
        return (x - 640) / k, (y - 720) / k

    def block(pts, top, base=0, roof=0, shape=''):
        p.append(h.part(s.ring([q(x, y, top) for x, y in pts]), base, top, roof, shape))

    def rect(x0, y0, x1, y1, top, base=0, **k):
        block([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], top, base, **k)

    def facet(*tri):
        """One flat, tilted piece of the folded roof, through three points (x, y, height)."""
        (a, b, z0), (c, d, z1), (e, f, z2) = [q(*t) + (t[2],) for t in tri]
        det = (c - a) * (f - b) - (e - a) * (d - b)
        ga = ((z1 - z0) * (f - b) - (z2 - z0) * (d - b)) / det
        go = ((c - a) * (z2 - z0) - (e - a) * (z1 - z0)) / det
        lo, hi = min(z0, z1, z2), max(z0, z1, z2)
        r = h.part(s.ring([(a, b), (c, d), (e, f)]), round(lo - 0.5, 2), hi, round(hi - lo, 2), 'skillion' if hi - lo > 0.05 else '')
        if hi - lo > 0.05:
            r[5] = round((95.7 + math.degrees(math.atan2(-go, -ga))) % 360, 1)    # the way it falls
        p.append(r)

    def strip(one, two):
        for i in range(len(one) - 1):
            facet(one[i], one[i + 1], two[i])
            facet(one[i + 1], two[i + 1], two[i])

    # the new galleries, stepping back along the drive
    gallery = [(38, 143), (232, 143), (232, 205), (318, 205), (318, 268), (390, 268), (390, 295), (462, 295), (462, 430), (530, 430), (530, 685),
               (245, 685), (245, 460), (230, 460), (230, 378), (135, 378), (135, 355), (38, 355)]
    block(gallery, 12.6)
    rect(530, 535, 575, 685, 10.5)
    # the art school and the loading side on the west
    school = [(78, 685), (572, 685), (560, 765), (500, 860), (480, 900), (480, 1130), (257, 1130), (257, 825), (78, 825)]
    block(school, 4)
    rect(80, 490, 245, 600, 4.4)
    rect(105, 600, 245, 685, 3.6)
    # the 1937 building south of the court, its lift house, the two-storey range beside it
    rect(635, 665, 830, 820, 10.3)
    rect(785, 820, 836, 860, 13)
    block([(830, 540), (866, 540), (866, 687), (886, 687), (886, 820), (830, 820)], 9.5)
    # lecture hall, theatre, stage tower, back stage, offices
    rect(637, 820, 785, 978, 3.6)
    rect(785, 860, 886, 950, 5.4)
    rect(637, 978, 790, 1090, 7.8)
    rect(790, 950, 917, 1145, 16.5)
    rect(828, 1016, 878, 1090, 17.9, 16.5, roof=1.4, shape='hipped')
    block([(866, 532), (963, 532), (963, 598), (1035, 598), (1035, 948), (886, 948), (886, 687), (866, 687)], 5.5)
    rect(917, 948, 1108, 1110, 5.3)
    rect(640, 1090, 1018, 1175, 2.8)
    # the spine under the long roof, and the glass halls under its fans
    block([(583, 640), (632, 640), (632, 975), (535, 975), (505, 950), (500, 890), (535, 835), (568, 765), (582, 690)], 11)
    block([(500, 975), (632, 975), (632, 1115), (595, 1135), (500, 1090), (480, 1060)], 7.6)
    c = (632, 1125)
    block([(500, 1090), (595, 1135), (632, 1100)] + [(c[0] + .62 * (x - c[0]), c[1] + .62 * (y - c[1])) for x, y, _ in S3[:1:-1]], 3.6)
    # the room on stilts over the drive: posts, floor, glass
    court = [(820, 533), (760, 531), (703, 534), (670, 548), (645, 582), (637, 640)]
    for x, y in ((625, 440), (690, 432), (755, 432), (830, 440), (690, 510), (770, 505), (845, 505), (620, 540)):
        a, o = q(x, y, 0)
        p.append(h.part(s.circle(a, o, 0.5, 10), 0, 5.5))
    block([(603, 408), (866, 408), (866, 533)] + court + [(583, 640), (590, 560), (603, 520)], 6.7, 5.5)
    block([(612, 418), (857, 418), (860, 530), (820, 533)] + court[1:] + [(585, 640), (594, 560), (612, 520)], 10.5, 6.7)
    # the roof: folded edge on the north, level spine, three fans on the south
    inner = [(x, y, 11.6) for x, y in N_IN]
    strip(N_EDGE, inner)
    block(N_IN + COURT + [(632, 830), (530, 830), (565, 765), (580, 690), (585, 660), (545, 625), (570, 560)], 11.6, 11)
    line = [(x, 830, 11.6) for x in (530, 550, 570, 590, 610, 632)]
    strip(S1, line)
    inner2 = [(x, 950, 7.9) for x in (520, 535, 550, 566, 582, 598, 615, 632)]
    strip(S2, inner2)
    for i in range(len(S3) - 1):
        facet(S3[i], S3[i + 1], (632, 1125, 4.4))

    g = [q(x, y, 0) for x, y in [(38, 143), (232, 143), (232, 205), (318, 205), (318, 268), (390, 268), (390, 295), (462, 295), (462, 430), (530, 430),
         (530, 535), (570, 560), (578, 450), (580, 385), (628, 363), (683, 375), (740, 362), (795, 373), (848, 362), (888, 405), (883, 468),
         (890, 500), (880, 532), (963, 532), (963, 598), (1035, 598), (1035, 940), (1108, 948), (1108, 1110), (1018, 1110), (1018, 1175),
         (795, 1175), (803, 1222), (772, 1275), (762, 1350), (680, 1350), (605, 1392), (550, 1335), (480, 1300), (480, 1250), (437, 1205),
         (455, 1130), (257, 1130), (257, 825), (78, 825), (78, 685), (80, 490), (230, 490), (230, 378), (135, 378), (135, 355), (38, 355)]]
    return {'o': [s.ring(g)], 'p': p, 'v': 190, 'g': [
        '..#...#...#',
        '.###.###.##',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '.#.#...#.#.',
        '.#.#...#.#.']}
