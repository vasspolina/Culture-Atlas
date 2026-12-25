"""Rijksmuseum Twenthe, Lasondersingel 129, Enschede (K. Muller and A.K. Beudt, 1929-1930; north wing 1938; east
office wing 1970s; renovation and courtyard hall by Ben van Berkel, 1994-1996).

Sources: the Rijksmonument register entry 510640 (a castle-like ring of wings round a large courtyard; a two-storey
entrance wing on the corner of the Lasondersingel and the H.B. Blijdensteinlaan with hexagonal corner towers, steep
hipped roofs and a ridge turret with a pear-shaped cap; long one-storey wings with saddle and hipped roofs along both
streets); Wikimedia Commons photographs of the entrance front ("Enschede - 2021 - Rijksmuseum Twenthe.jpg", the RCE
"Overzicht voorgevel" and "Enschede Rijksmuseum Twenthe.jpg"); the PDOK aerial photograph; OpenStreetMap's BAG outline
(relation with two courts), which matches the aerial view. No heights are published: all are estimated from the
photographs, taking the central bay between the towers (11 m in the outline) as the scale: entrance wing eaves about
9.5 m, its hipped roof to about 17 m, the turret to about 22 m; the one-storey wings about 6 m to the eaves and 11 to
12 m to the ridge. The 1996 hall in the south court and the 1970s east block are flat-roofed (aerial), heights guessed.
The north court is roofed over (aerial). The curved garden wall east of the building is left out.

The wings are given in metres east and north of the pin (frame `g`: along = north, out = east). The entrance wing has
its own frame `s`: `along` runs along its front from the Blijdensteinlaan side (north-west) to the Lasondersingel side
(south-east), `out` points from the front out to the street corner (south-west); the entrance door is at the origin.
"""

OUTER = [
    (-33.4, -36.0), (-33.7, -35.9), (-34.1, -35.7), (-34.5, -35.4), (-34.8, -35.1), (-35.0, -34.8), (-35.2, -34.4), (-35.4, -34.0),
    (-35.4, -33.5), (-35.4, -33.1), (-35.4, -32.7), (-35.2, -32.3), (-35.0, -31.9), (-34.8, -31.5), (-34.5, -31.2), (-33.0, -30.1),
    (-34.0, -28.9), (-31.3, -26.8), (-31.8, -26.2), (-28.3, -15.4), (-29.5, -15.0), (-29.2, -14.1), (-29.1, -14.1), (-25.4, -2.8),
    (-25.5, -2.7), (-23.8, 2.5), (-23.7, 2.5), (-19.8, 14.3), (-19.9, 14.3), (-17.4, 21.9), (-17.3, 21.8), (-16.2, 25.4),
    (-15.0, 25.1), (-11.3, 36.6), (-12.5, 37.0), (-12.3, 37.7), (-12.2, 37.6), (-8.9, 47.5), (-9.0, 47.6), (-8.9, 48.1),
    (-8.5, 48.3), (-8.4, 48.2), (-7.5, 48.7), (-7.6, 48.8), (-7.2, 49.0), (-6.6, 48.8), (-6.6, 48.7), (7.3, 44.4),
    (7.4, 44.5), (7.9, 44.3), (7.7, 43.7), (19.0, 40.2), (19.2, 40.9), (19.9, 40.7), (28.2, 38.0), (28.2, 38.1),
    (29.3, 37.8), (29.1, 37.4), (28.7, 37.5), (28.6, 37.3), (28.5, 37.4), (26.7, 30.2), (25.2, 30.7), (20.5, 15.9),
    (27.5, 13.7), (26.3, 9.9), (33.0, 1.7), (32.2, -2.1), (33.7, -3.8), (34.5, -3.9), (34.3, -2.6), (35.8, -2.5),
    (37.0, -2.6), (37.8, -2.8), (39.1, -3.5), (40.0, -4.3), (40.7, -5.3), (41.2, -6.5), (41.4, -7.5), (41.5, -11.1),
    (41.8, -19.5), (55.8, -19.6), (56.3, -36.6), (56.1, -38.0), (45.1, -38.8), (43.6, -37.6), (43.6, -36.8), (39.3, -37.2),
    (40.0, -43.4), (29.8, -44.3), (29.5, -43.1), (17.8, -44.3), (18.0, -45.4), (6.0, -46.5), (5.8, -45.4), (-5.9, -46.4),
    (-5.8, -47.6), (-12.6, -48.2), (-12.6, -47.8), (-12.9, -46.9), (-15.2, -47.1), (-16.6, -45.7), (-21.0, -48.6), (-21.5, -48.8),
    (-22.1, -49.0), (-23.1, -48.9), (-23.7, -48.7), (-24.1, -48.4), (-24.4, -48.1), (-24.6, -47.7), (-24.8, -47.2), (-25.0, -46.8),
    (-25.0, -46.4), (-25.0, -45.9), (-24.9, -45.5), (-24.8, -45.1), (-24.5, -44.7), (-24.3, -44.4), (-23.9, -44.1), (-27.8, -39.1),
    (-30.8, -35.4), (-31.1, -35.6), (-31.5, -35.8), (-31.9, -36.0), (-32.3, -36.1), (-32.9, -36.1)]
COURT = [
    (-8.8, 10.5), (-12.4, 11.7), (-23.7, -23.4), (-20.9, -26.9), (-20.0, -26.4), (-16.6, -27.5), (-13.0, -32.1), (-12.7, -35.6),
    (-7.4, -35.1), (-7.2, -36.6), (24.0, -33.7), (24.0, -33.2), (25.7, -33.1), (23.4, -8.4), (22.9, -8.5), (23.0, -8.1),
    (21.4, -8.3), (14.5, 0.6), (15.1, 2.8), (13.7, 3.3), (12.2, -1.2), (10.6, -0.6), (9.9, -3.2), (11.2, -3.5),
    (9.9, -8.2), (-13.0, -3.0), (-13.0, -1.7), (-11.1, 6.5), (-10.2, 6.1)]

def draw(h):
    g = h.site(0)
    part = h.part
    def en(pts):
        return g.ring([(n, e) for e, n in pts])
    s = h.site(142, 52.2276996, 6.8968059)
    p = []
    # The entrance wing: a deep two-storey block under a steep hipped roof, its ridge running back from the front.
    p.append(part(s.box(-7.6, 9.0, -14.0, 0.0), 0, 17.0, 7.5, 'hipped'))
    # The three-sided bay on its courtyard side.
    p.append(part(s.box(-5.0, 3.6, -16.2, -13.5), 0, 7.0, 2.5, 'hipped'))
    # The hexagonal towers at the front corners, with pointed roofs.
    for a in (-7.6, 9.0):
        p.append(part(s.circle(a, 0.0, 3.0, 6), 0, 15.5, 6.0, 'pyramidal'))
    # The turret on the ridge: a slate base, an open lantern and the pear-shaped cap.
    p.append(part(s.box(-0.5, 2.0, -7.5, -5.0), 15.0, 18.5))
    p.append(part(s.circle(0.75, -6.25, 1.0, 8), 18.5, 22.5, 2.0, 'onion'))
    # The one-storey wings round the courts.
    p.append(part(en([(-18.5, -47.8), (40.0, -43.6), (39.3, -36.0), (-14.0, -35.0)]), 0, 12.0, 6.0, 'hipped'))  # Lasondersingel
    p.append(part(en([(-31.3, -26.8), (-8.9, 48.4), (-0.6, 45.6), (-23.4, -22.3)]), 0, 11.5, 5.5, 'hipped'))  # Blijdensteinlaan
    p.append(part(en([(-8.5, 48.6), (29.0, 37.8), (26.8, 30.3), (-4.9, 40.0)]), 0, 11.0, 5.0, 'hipped'))     # north (1938)
    p.append(part(en([(18.3, 34.0), (28.8, 37.5), (20.3, 12.0), (11.5, 10.7)]), 0, 11.0, 5.0, 'hipped'))    # north-east
    p.append(part(en([(-12.4, 11.7), (-9.9, 19.4), (4.5, 14.9), (12.0, 10.7), (14.5, 3.0), (-8.8, 10.5)]), 0, 11.0, 5.0, 'hipped'))  # between the courts
    p.append(part(en([(23.2, -6.5), (33.5, -3.5), (37.5, -44.0), (25.7, -45.0)]), 0, 12.0, 6.0, 'hipped'))   # east
    # The polygonal pavilion in the north-east angle.
    p.append(part(g.circle(2.0, 24.0, 9.5, 8), 0, 14.0, 7.0, 'pyramidal'))
    # Flat-roofed additions: the 1996 hall in the south court, the roofed north court, the east office block.
    p.append(part(en([(-12.8, 7.5), (10.4, 0.8), (9.6, -7.6), (-12.8, -2.8)]), 0, 7.5))
    p.append(part(en([(-9.9, 19.4), (-3.3, 39.5), (18.8, 32.7), (12.0, 10.7)]), 0, 6.0))
    p.append(part(en([(41.8, -19.5), (55.8, -19.6), (56.2, -37.5), (44.0, -38.5)]), 0, 7.5))
    o = [en(OUTER), en(COURT)]
    # The mark: the entrance front, the turret over the hipped roof between the two pointed towers.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '###########',
            '###.###.###',
            '###########',
            '###.###.###',
            '###########']
    # Seen from the street corner, as in the photographs: the camera looks north-east at the entrance front.
    return {'o': o, 'p': p, 'v': 52, 'g': mark}
