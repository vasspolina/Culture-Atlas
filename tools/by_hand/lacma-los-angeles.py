"""LACMA, Los Angeles County Museum of Art, 5905 Wilshire Boulevard: the museum's own buildings on its campus.

The record stands for the museum, which keeps several buildings in Hancock Park: the David Geffen Galleries (Peter
Zumthor with SOM, opened April 2026), a single long gallery floor lifted on concrete pavilions and carried over Wilshire
Boulevard; the Broad Contemporary Art Museum (BCAM, Renzo Piano, 2008); the Resnick Pavilion (Piano, 2010); the BP Grand
Entrance canopy between them, where the pin falls; and the Pavilion for Japanese Art (Bruce Goff, 1988). The Saban
Building belongs to the Academy Museum and is left out. OpenStreetMap had matched only the Grand Entrance canopy (one
42 m square roof at 8.3 m); its outlines of the Geffen Galleries (the roof, the glazed gallery floor and eight ground
pavilions), BCAM, Resnick and the Japanese pavilion are kept here, converted to metres.

Published: the Geffen gallery floor sits about 30 ft (9.1 m) above grade on pavilions about 30 ft tall (LACMA, ArchEyes,
Architizer); the building is about 900 ft long. BCAM's 29.4 m to the top of its roof canopy is the Los Angeles County
building survey height carried in OpenStreetMap. Estimated from photographs (Wikimedia Commons: "Exterior of the David
Geffen Galleries at LACMA, October 2026", the ArchEyes exterior views 5, 7 and 11, "LACMA BCAM and palm trees",
"LACMA-Pavillion-Japanese-Art-Los-Angeles-04-2014"): the Geffen floor slab 9.1 to 11 m, the glazed gallery band to
16.5 m and the thin roof slab that overhangs it to 18 m; BCAM's travertine block to 22 m under its sawtooth skylights;
Resnick's walls 8 m with sawtooth peaks at 14 m; the Japanese pavilion at about 11 m, drawn flat (its curved roofs
and masts are not modelled). The sawtooth ridges are drawn running east-west, to the north light.

`along` runs east-south-east along Wilshire Boulevard and the campus grid (bearing 98); `out` runs south-south-west,
square to it. The pin is the origin, under the Grand Entrance canopy; Wilshire lies at about out = 60 to 90.
"""


# Outlines as OpenStreetMap maps them (ways 1528280559, 1352498501, 426357516, 913293591), in metres (along, out).
ROOF = [(96.2, -35.1), (46, -63), (44.4, -63.8), (42.5, -64.5), (40.1, -64.4), (36.8, -63.4), (34.4, -62), (31.5, -59.5),
        (29.5, -56.5), (27.5, -53.1), (25.9, -48.7), (25, -42.8), (25, -37.4), (25.5, -32.8), (26.8, -28.3), (30.7,
        -20.8), (40.6, -8.9), (51.9, 2.5), (57.7, 7.2), (58.7, 7.8), (68.5, 12.9), (71.3, 13.9), (79, 16.8), (110.1,
        27.6), (140.3, 37.3), (159.4, 43.6), (163.8, 46.3), (167, 48.1), (169.8, 49.6), (170.8, 50.7), (173.2,
        53.1), (175.9, 57.4), (176.9, 60.8), (177.5, 62.7), (177.9, 66.3), (177.7, 70.4), (177.5, 71.6), (176.7,
        75), (173.6, 81.2), (170.9, 86.5), (154.9, 118.7), (153.8, 121.9), (153.2, 125.1), (153.3, 128.5), (154.3,
        131), (156.9, 133.8), (161.1, 136.1), (166.2, 137.9), (176.2, 139.5), (198.2, 140.6), (201.9, 140.1), (205,
        139.2), (206.7, 137.3), (208.4, 134.2), (211.4, 119.3), (213.7, 108.6), (215.3, 99.3), (216.2, 94.5),
        (218.1, 83.8), (218.7, 79.6), (220.2, 68.8), (221.2, 61.8), (221.3, 58.2), (221.5, 54.4), (221.3, 49.2),
        (221.2, 46.7), (220.5, 41.2), (218.9, 30.4), (216.7, 19.7), (215, 15.5), (205.9, -3), (203.8, -5.1), (201.4,
        -6.1), (198.5, -6.3), (195.3, -5.5), (167.7, 6.6), (164.6, 7.4), (160.8, 7.6), (159.9, 7.4), (157.3, 6.8),
        (153.6, 4.4), (151.2, 1.2), (149.1, -4.7), (146.1, -17.8), (137.7, -46.3), (135.8, -50.1), (131.4, -54.7),
        (128.7, -56.1), (124.8, -56.7), (121.9, -56.5), (119.3, -54.6), (104.8, -36.1), (102.3, -34.3), (98.5,
        -34.5)]
GALLERY = [(200, -3), (214.7, 21.7), (219.5, 62.3), (205, 135.8), (163.4, 132.3), (157.4, 124.6), (158.7, 118.2), (162.1,
           119.1), (165.5, 120), (177.9, 80.1), (179.5, 73.6), (179.6, 67.5), (179.1, 61.8), (176.7, 55.5), (174.2,
           51.8), (171, 48.8), (165.7, 45.4), (159.6, 42.1), (95.6, 20.6), (96.2, 18.8), (97, 16.5), (71.7, 7.4),
           (30, -37.9), (40.6, -57.7), (96.1, -33.1), (99.6, -32.5), (102.5, -32.7), (105.3, -34.5), (121.5, -53),
           (135.3, -45.6), (147.4, -4.3), (149.9, 1.3), (152.4, 4.5), (156.5, 7.2), (161, 8.9), (165.2, 8.5),
           (170.4, 7)]
CANOPY = [(18.6, 9.5), (0.7, 9.9), (-18.1, 10.1), (-18.1, 1.6), (-18.1, -1.1), (-18.2, -4.7), (-18.2, -7.1), (-18.2, -10),
          (-18.3, -27.4), (0.4, -27.5), (19, -27.6), (19, -16.1), (19.1, -10.3), (19.1, -7.4), (19.1, -5)]
JAPAN = [(208.5, -52), (209.8, -55.9), (210.9, -58.1), (211.5, -58.4), (211.1, -59.8), (211.9, -59), (214.1, -59.1), (217,
         -58.9), (220.7, -58), (223.9, -56.7), (226, -55.6), (229.2, -53.5), (232.1, -50.6), (234.8, -47.1), (235.4,
         -46.1), (235.5, -45.5), (236.3, -45.2), (235.5, -44.8), (234.8, -43.5), (233.2, -41), (230.9, -38.1),
         (227.8, -35.9), (223.9, -33.5), (219.9, -32), (215.4, -31.1), (213, -31), (212.3, -31.2), (211.4, -30.4),
         (211.5, -31), (211.5, -31.6), (210.7, -32.7), (209.3, -35.8), (208.6, -38), (208.3, -36.4), (207.8, -35.9),
         (207.1, -35.8), (207.8, -33.8), (206.6, -33.5), (205.3, -33.6), (204.1, -34.1), (203, -35), (202.4, -36.1),
         (202.1, -37.5), (200.7, -37.5), (197.1, -37.8), (196.1, -37.8), (194.6, -38.2), (193.7, -37.9), (191.7,
         -36.7), (188.3, -34.5), (183.9, -33), (179.4, -32.3), (177.3, -32.1), (175.8, -36.4), (174.9, -40.1),
         (174.3, -43.3), (174.3, -44.5), (173.6, -44.4), (173.8, -45.3), (174.3, -46.5), (174.3, -47.9), (175.1,
         -51.2), (175.8, -53.7), (177.7, -57.6), (182.9, -57.4), (188, -56), (190.3, -54.8), (190.7, -55.3), (191.4,
         -54.7), (191.1, -54.2), (193.4, -52.8), (195, -51.3), (196.3, -52.3), (197.7, -52.4), (198.4, -52.5),
         (200.1, -52.4), (201.8, -51.9), (202.3, -54.1), (203.4, -55.5), (204.7, -56.3), (205.9, -56.6), (206.9,
         -56.5), (207.3, -56.8), (207.9, -57.1), (207.2, -54.8), (208.2, -53.5), (208.4, -52.2)]


def draw(h):
    s = h.site(98)
    part = h.part

    def ring(pts):
        return s.ring(pts)
    p = []
    # The David Geffen Galleries: the roof as OpenStreetMap outlines it (also the building's outline), the glazed
    # gallery floor inside it, and the concrete pavilions that carry them; the eighth, south of Wilshire, holds the theatre.
    cores = [
        [(44.5, -48.4), (35.6, -38.6), (41, -33.7), (51.7, -23.9), (65.5, -11.3), (74.4, -21), (60.6, -33.7), (49.9, -43.4)],
        [(130.2, -44), (135.1, -27.2), (127.9, -25.1), (120.7, -22.9), (115.7, -39.7)],
        [(106.1, 2.6), (101.7, 7.4), (97.4, 12.1), (75.8, -7.7), (80.2, -12.5), (84.5, -17.2)],
        [(119.8, 21.6), (133.6, 17.5), (124.6, -13), (110.8, -9)],
        [(149.5, 25.3), (161.7, 37.7), (164.4, 35), (169.9, 29.7), (173.3, 26.4), (178.7, 21.1), (181.5, 18.4), (186.5, 23.5), (193.1, 17), (182.4, 6.1), (175.8, 12.5), (173, 15.3), (167.6, 20.6), (164.2, 23.9), (157.7, 17.3), (152.3, 22.6)],
        [(209.3, 43), (211.8, 31.7), (212.6, 28.4), (204.4, 26.6), (196.2, 24.8), (195.5, 28), (192.9, 39.4), (201.1, 41.2)],
        [(183.7, 88.3), (181.1, 100.5), (176.8, 119.9), (175.9, 124.2), (201, 129.7), (201.9, 125.4), (206.2, 106), (208.8, 93.8)],
    ]
    for c in cores:
        p.append(part(ring(c), 0, 9.1))
    p.append(part(ring(GALLERY), 9.1, 11.0))      # the floor slab
    p.append(part(ring(GALLERY), 11.0, 16.5))     # the glazed gallery band
    p.append(part(ring(ROOF), 16.5, 18.0))        # the roof slab, overhanging the glass
    # The BP Grand Entrance: Piano's steel canopy at the pin, on thin columns.
    p.append(part(ring(CANOPY), 7.3, 8.3))
    # BCAM: two travertine blocks joined by the stair hall, as OpenStreetMap outlines them, under four sawtooth bays.
    bcam = [(-58.9, 11.7), (-58.9, 7.7), (-57.6, 7.7), (-57.7, 5.1), (-33.5, 5.1), (-33.5, 7.6), (-32.5, 7.6), (-32.5, 39.1),
            (-33.4, 39.1), (-33.4, 42.5), (-57.7, 42.4), (-57.7, 39.3), (-58.9, 39.3), (-58.9, 37.1), (-71.1, 37.1),
            (-71.1, 39.2), (-72.0, 39.2), (-72.0, 42.8), (-96.3, 42.7), (-96.3, 39.4), (-97.8, 39.4), (-97.8, 7.5),
            (-96.4, 7.5), (-96.4, 5.2), (-72.2, 5.3), (-72.2, 7.7), (-71.2, 7.7), (-71.2, 11.7)]
    p.append(part(ring(bcam), 0, 22.0))
    for i in range(4):
        o0 = 5.2 + i * 9.375
        p.append(part(s.box(-97.8, -32.5, o0, o0 + 9.375), 22.0, 29.4, 7.4, 'gabled'))
    # The Resnick Pavilion, north of BCAM: one tall floor under six sawtooth bays.
    p.append(part(s.box(-98.7, -38.1, -91.3, -17.2), 0, 8.0))
    for i in range(6):
        o0 = -91.3 + i * (74.1 / 6)
        p.append(part(s.box(-98.7, -38.1, o0, o0 + 74.1 / 6), 8.0, 14.0, 6.0, 'gabled'))
    # The Pavilion for Japanese Art, at the east end of the campus by the tar pits.
    p.append(part(ring(JAPAN), 0, 11.0))
    outline = [ring(ROOF), ring(CANOPY), ring(bcam), s.box(-98.7, -38.1, -91.3, -17.2), ring(JAPAN)]
    # Its mark: the Geffen Galleries' long roof slab over the glass band, lifted on its concrete pavilions.
    mark = ['...........',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '..#######..',
            '...##..##..',
            '...##..##..',
            '...##..##..']
    # Seen from the south, across Wilshire: the galleries' bridge over the boulevard, BCAM and Resnick behind to the left.
    return {'o': outline, 'p': p, 'v': 8, 'g': mark}
