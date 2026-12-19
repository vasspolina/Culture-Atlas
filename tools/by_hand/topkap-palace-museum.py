"""Topkapı Palace, Istanbul (built for Mehmed II from 1460 to 1478; enlarged into the nineteenth century: the kitchens'
chimneys by Mimar Sinan after the fire of 1574, the Baghdad Kiosk 1639, the Tower of Justice rebuilt under Mahmud II
and Abdülaziz; a museum since 1924).

The record is the palace, so the model is the palace's inner precinct, from the Gate of Salutation to the kiosks of the
Fourth Court, not one building in it. The pin falls in the Third Court, beside the Mosque of the Ağas, inside the
palace (OpenStreetMap way 335415778, "Topkapı Sarayı"). Sources: OpenStreetMap, which outlines the buildings of the
three inner courts and the Harem but gives no heights; an Esri World Imagery aerial (z18) laid out in this frame, which
matches those outlines and shows the row of domes on the kitchens; photographs on Wikimedia Commons ("Istanbul
asv2020-02 img14 Topkapı Palace.jpg", the Gate of Salutation from the First Court; "Tower of Justice Topkapi 2007.jpg"
and "Tower of Justice seen from the Second Courtyard of Topkapi Palace.jpg"; "20180115 Topkapi 8175 (25290480587).jpg",
the Gate of Felicity; "Turkey, Istanbul, Topkapi Palace (3944778057).jpg", the kitchen street and its chimneys); the
English Wikipedia article (two octagonal towers with pointed roofs on the Gate of Salutation; ten domed kitchens and two
rows of twenty chimneys).

Published: no heights. Estimated from the photographs, scaled by people in them: the Tower of Justice, a stone shaft to
about 18 m, the arcaded lantern stage to 27 m and the lead spire to 37 m (a tour blog gives 45 m, perhaps from the
lower Harem side); the Gate of Salutation's towers about 7 m across, 15 m to the eaves and 24 m to the finial, its
crenellated wall 11 m; the kitchens' walls 9 m with domes to 14 m and chimneys to 15.5 m; the court ranges 7 to 10 m
under low lead roofs; the Harem 12 m with its largest domes to about 20 m (their places read off the aerial). The
terraces of the Fourth Court are not drawn: every part stands on the ground.

The frame `s` has its origin at the pin and bearing 28: `along` runs north-north-east up the axis of the courts, from
the Gate of Salutation (along -200) through the Gate of Felicity (along -38 to -16) to the Baghdad Kiosk (along 120 to
149); `out` runs east-south-east, from the Harem (out -118 to -19) to the kitchens (out 77 to 118). The Tower of
Justice stands at along -84 to -76, out -31 to -23. Footprints are OpenStreetMap's, in this frame, to 0.1 m.
"""

# OpenStreetMap footprints, as (along, out) in the frame of draw().
F = {
    'kitchens': [(-190.8, 79.9), (-97.5, 78.3), (-34.1, 77.3), (-31.2, 77.2), (-29.5, 77.2), (-29.5, 83.9), (-25.7, 83.9), (-25.6, 89.9), (-25.2, 114.6), (-198.4, 117.5), (-198.6, 104.1), (-143.8, 103.2), (-139.8, 103.1), (-139.9, 95.4), (-33.8, 93.6), (-33.8, 89.9), (-124.7, 91.4), (-124.7, 89.9), (-144.0, 90.2), (-190.6, 91.0), (-190.6, 87.0)],
    'baltacilar': [(-93.3, -32.6), (-93.3, -30.9), (-93.3, -30.8), (-93.3, -29.0), (-84.5, -29.0), (-84.5, -30.9), (-83.6, -53.5), (-91.7, -54.3), (-89.9, -83.1), (-140.9, -88.5), (-194.9, -94.6), (-196.3, -81.2), (-107.4, -71.7), (-107.7, -64.1), (-114.2, -64.5), (-114.8, -50.1), (-115.2, -40.5), (-96.8, -39.0), (-92.8, -38.6)],
    'salutation': [(-203.6, 6.9), (-202.3, 5.6), (-200.5, 5.5), (-200.5, -0.2), (-197.6, -0.2), (-191.4, -0.2), (-191.6, -2.6), (-176.8, -2.7), (-176.6, 16.4), (-176.4, 41.8), (-191.8, 41.7), (-200.1, 41.9), (-200.2, 28.4), (-202.1, 28.4), (-203.4, 27.1), (-203.5, 25.3), (-202.2, 24.0), (-200.3, 23.9), (-200.3, 15.9), (-200.4, 10.0), (-202.3, 10.0), (-203.6, 8.7)],
    'kitchen_gate': [(-190.6, 87.0), (-197.8, 87.1), (-198.1, 74.8), (-207.4, 75.1), (-208.2, 42.1), (-200.1, 41.9), (-191.8, 41.7), (-190.8, 79.9)],
    'nw_portico': [(-197.6, -0.2), (-198.0, -46.1), (-192.1, -45.8), (-191.6, -2.6), (-191.4, -0.2)],
    'besir_aga': [(-189.5, -72.2), (-189.8, -70.6), (-191.3, -59.9), (-178.8, -58.1), (-177.8, -65.3), (-177.1, -70.5)],
    'nw_range': [(-93.3, -32.6), (-92.8, -38.6), (-96.8, -39.0), (-115.2, -40.5), (-164.1, -44.5), (-164.6, -38.5), (-95.7, -32.8)],
    'divan_roof': [(-95.8, -29.0), (-93.3, -29.0), (-84.5, -29.0), (-84.3, -22.5), (-84.1, -10.9), (-57.3, -12.0), (-57.2, -6.4), (-96.3, -6.0)],
    'divan': [(-84.1, -10.9), (-84.3, -22.5), (-75.6, -22.7), (-62.1, -23.0), (-57.5, -23.1), (-57.3, -12.0), (-78.4, -11.2)],
    'treasury': [(-57.5, -23.1), (-57.3, -12.0), (-57.2, -6.4), (-29.6, -6.7), (-24.9, -6.8), (-25.0, -19.7), (-41.4, -19.0), (-42.5, -24.3)],
    'tower': [(-84.5, -30.9), (-75.7, -31.1), (-75.6, -22.7), (-84.3, -22.5), (-84.5, -29.0)],
    'felicity': [(-31.2, 77.2), (-31.4, 53.1), (-38.1, 53.2), (-38.2, 45.1), (-38.3, 36.8), (-31.5, 36.7), (-31.7, 17.5), (-29.4, 17.5), (-29.6, -6.7), (-24.9, -6.8), (-17.2, -6.8), (-16.9, 29.6), (-16.7, 44.9), (-16.6, 60.9), (-16.4, 89.9), (-25.6, 89.9), (-25.7, 83.9), (-29.5, 83.9), (-29.5, 77.2)],
    'audience': [(10.3, 29.5), (12.3, 31.6), (12.4, 56.3), (12.4, 58.3), (10.4, 60.7), (-7.8, 60.7), (-16.6, 60.9), (-16.7, 44.9), (-16.9, 29.6), (-14.3, 29.5)],
    'library': [(18.9, 29.1), (15.9, 29.0), (15.8, 38.1), (18.8, 38.1), (18.7, 42.8), (28.9, 42.9), (29.0, 38.3), (30.5, 38.3), (32.0, 38.3), (32.1, 29.3), (30.6, 29.3), (29.1, 29.2), (29.2, 23.9), (19.0, 23.7)],
    'agas': [(5.3, -13.6), (2.5, -14.8), (-2.8, -2.2), (22.4, 8.3), (24.7, 2.9), (27.6, -4.2)],
    'has_oda': [(62.6, 5.1), (38.6, 4.9), (37.4, 2.4), (24.7, 2.9), (27.6, -4.2), (5.3, -13.6), (5.7, -21.1), (63.0, -21.6)],
    'privy': [(84.0, -29.7), (65.3, -30.1), (63.2, -30.1), (63.0, -21.6), (62.6, 5.1), (69.7, 5.3), (69.7, 19.6), (89.8, 19.2), (89.4, 5.5), (98.4, 5.5), (98.6, -14.4), (99.1, -28.7)],
    'conqueror': [(31.4, 95.2), (27.6, 101.4), (27.5, 114.4), (86.8, 113.3), (86.3, 84.0), (71.3, 84.3), (71.4, 86.9), (69.5, 86.9), (32.0, 87.5), (31.2, 87.5)],
    'seferli': [(-1.8, 114.2), (-2.0, 102.9), (-2.9, 88.2), (31.2, 87.5), (31.4, 95.2), (27.6, 101.4), (27.5, 114.4)],
    'se_range': [(-2.0, 102.9), (-1.8, 114.2), (-25.2, 114.6), (-25.6, 89.9), (-16.4, 89.9), (-12.9, 89.8), (-12.7, 103.1)],
    'ne_range_e': [(69.8, 58.6), (69.9, 84.2), (71.3, 84.3), (86.3, 84.0), (93.1, 84.0), (93.0, 77.0), (92.9, 58.4)],
    'ne_range_w': [(69.7, 22.0), (69.8, 55.5), (93.3, 55.3), (93.4, 42.2), (90.7, 42.2), (90.3, 21.9)],
    'baghdad': [(123.1, -37.5), (121.0, -24.9), (119.9, -17.7), (145.9, -13.5), (147.6, -23.7), (149.1, -33.3), (144.6, -34.0), (145.5, -39.1), (128.3, -41.9), (127.5, -36.8)],
    'revan': [(98.4, 5.5), (110.1, 5.7), (110.6, -14.1), (98.6, -14.4)],
    'mecidiye': [(120.4, 75.0), (120.7, 89.9), (126.7, 89.7), (126.7, 91.3), (132.8, 91.2), (132.8, 89.6), (149.5, 89.3), (149.5, 90.9), (155.8, 90.8), (155.8, 89.2), (160.4, 89.1), (160.1, 74.3), (127.6, 74.9)],
    'sofa': [(133.4, 6.9), (133.1, 10.6), (137.9, 10.8), (137.3, 19.7), (127.6, 19.2), (125.5, 19.1), (119.7, 18.6), (120.2, 9.8), (127.0, 10.2), (127.2, 6.6), (124.7, 6.4), (125.2, -1.7), (138.5, -1.0), (138.1, 7.2)],
    'circumcision': [(99.1, -28.7), (99.9, -40.8), (84.8, -41.8), (84.6, -38.5), (84.0, -29.7)],
    'harem': [(26.9, -71.6), (32.7, -70.9), (31.1, -60.4), (37.1, -58.4), (36.2, -50.4), (35.0, -33.8), (55.1, -33.0), (55.6, -45.1), (67.7, -44.5), (67.4, -39.4), (65.3, -30.1), (63.2, -30.1), (63.0, -21.6), (5.7, -21.1), (-14.8, -20.1), (-25.0, -19.7), (-41.4, -19.0), (-42.5, -24.3), (-43.0, -32.6), (-62.0, -33.0), (-62.1, -23.0), (-75.6, -22.7), (-75.7, -31.1), (-84.5, -30.9), (-83.6, -53.5), (-91.7, -54.3), (-89.9, -83.1), (-90.2, -91.1), (-87.9, -118.5), (-33.9, -110.2), (-37.7, -80.3), (-29.1, -79.5), (-28.2, -85.7), (-12.0, -84.4), (-10.7, -94.9), (-2.3, -94.2), (-1.0, -106.9), (8.8, -105.9), (9.3, -111.0), (19.9, -109.9), (19.4, -104.5), (29.9, -103.4)],
}


def draw(h):
    s = h.site(28, 41.01298, 28.98407)
    part = h.part
    p = []
    R = {k: s.ring(v) for k, v in F.items()}

    def flat(name, top):
        p.append(part(R[name], 0, top))

    def roofed(name, top, roof, shape='hipped'):
        p.append(part(R[name], 0, top, roof, shape))

    # The Second Court. The Gate of Salutation: its crenellated block and the two octagonal towers with pointed roofs.
    flat('salutation', 11.0)
    for o in (7.8, 26.2):
        p.append(part(s.circle(-200.3, o, 3.5, 8), 0, 24.0, 9.0, 'cone'))
    flat('kitchen_gate', 8.0)
    flat('nw_portico', 6.0)
    # The kitchens: two ranges along the south-east side, the ten domed kitchens, and a chimney rising from each.
    flat('kitchens', 9.0)
    for i in range(10):
        a = -136 + 11.6 * i
        p.append(part(s.circle(a, 105.5, 5.0, 16), 9.0, 14.0, 5.0, 'dome'))
        p.append(part(s.circle(a, 96.5, 1.3, 12), 9.0, 15.5))
    # The north-west side: the Halberdiers' barracks and the long range beside the Harem, the Beşir Ağa mosque.
    flat('baltacilar', 9.0)
    flat('nw_range', 8.0)
    roofed('besir_aga', 9.0, 3.0, 'pyramidal')
    # The Imperial Council (Divan) under its broad roof, its portico, the Outer Treasury, and the Tower of Justice.
    roofed('divan', 12.0, 4.0)
    flat('divan_roof', 6.0)
    flat('treasury', 9.0)
    p.append(part(R['tower'], 0, 18.0))
    p.append(part(s.box(-83.7, -76.5, -30.4, -23.2), 18.0, 27.0))
    p.append(part(s.box(-83.5, -76.7, -30.2, -23.4), 27.0, 37.0, 10.0, 'pyramidal'))
    # The Gate of Felicity: the range across the court, the canopy and the small dome over the gate.
    flat('felicity', 9.0)
    p.append(part(s.circle(-27.0, 45.0, 4.0, 16), 9.0, 13.0, 3.5, 'dome'))
    # The Third Court: the Audience Chamber, the Library of Ahmed III, the Mosque of the Ağas, the Privy Rooms and the
    # Privy Chamber with its domes, the Conqueror's Pavilion (Treasury) and the ranges round the court.
    roofed('audience', 10.0, 3.0)
    flat('library', 8.0)
    p.append(part(s.circle(24.0, 33.5, 4.5, 16), 8.0, 12.0, 4.0, 'dome'))
    roofed('agas', 11.0, 3.0)
    flat('has_oda', 9.0)
    flat('privy', 10.0)
    p.append(part(s.circle(76.0, -15.0, 6.0, 16), 10.0, 17.0, 6.0, 'dome'))
    p.append(part(s.circle(87.0, -12.0, 5.0, 16), 10.0, 16.0, 5.0, 'dome'))
    flat('conqueror', 12.0)
    flat('seferli', 10.0)
    flat('se_range', 9.0)
    roofed('ne_range_w', 9.0, 2.0)
    roofed('ne_range_e', 9.0, 2.0)
    # The Fourth Court: the Baghdad Kiosk with its dome, the Yerevan Kiosk, the Circumcision Room, the Sofa Pavilion
    # and the Grand (Mecidiye) Kiosk.
    flat('baghdad', 8.0)
    p.append(part(s.circle(134.0, -27.5, 6.0, 16), 8.0, 15.0, 6.0, 'dome'))
    flat('revan', 8.0)
    p.append(part(s.circle(104.3, -4.3, 5.0, 16), 8.0, 13.0, 5.0, 'dome'))
    roofed('circumcision', 8.0, 2.0)
    flat('sofa', 8.0)
    flat('mecidiye', 11.0)
    # The Harem: one mass of rooms and courts behind the Divan and the Third Court, with its largest domes.
    flat('harem', 12.0)
    for a, o, r, top in ((-5.0, -75.0, 8.0, 20.0), (20.0, -68.0, 6.5, 19.0)):
        p.append(part(s.circle(a, o, r, 16), 12.0, top, top - 12.0, 'dome'))

    outline = [R[k] for k in F]
    # Its mark: the Gate of Salutation, two pointed towers either side of the crenellated gate.
    mark = ['.#.......#.',
            '.#.......#.',
            '###.....###',
            '###.....###',
            '###.#.#.###',
            '###########',
            '###########',
            '####...####',
            '###.....###',
            '###.....###']
    # From the First Court, looking north-north-east at the Gate of Salutation, with the Tower of Justice behind.
    return {'o': outline, 'p': p, 'v': 28, 'g': mark}
