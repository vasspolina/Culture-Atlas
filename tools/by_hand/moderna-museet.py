"""Moderna Museet, Skeppsholmen, Stockholm (Rafael Moneo, competition 1991, built 1994 to 1997, opened 1998), with
the Arkitekturmuseet (now ArkDes) that Moneo built into the same building, and the old naval drill hall, Exercishuset
(Fredrik Blom, 1851 to 1853), that it is joined to at the south-east end.

OpenStreetMap maps the whole complex as one building (way 24968443, wikidata Q1274511) and splits it into parts
that follow the roof well: the gallery rooms in the north-west wing, each square or oblong under its own pyramidal or
hipped roof, the flat-roofed spine along the lane to Tyghuset, the ArkDes hall in the middle, the drill hall and the
low wings beyond it. Its heights are too great for the wing (the flat roofs at 15 m, the pyramids to 19 to 23.5 m,
higher than Tyghuset beside it), and the ArkDes hall stands as a flat block 24 m high: that is the temporary weather
shelter that stood over the hall during its renovation (finished 2024), seen on both the Esri and the Bing aerial
images, not the building. The roof lanterns, the signature of the building, are not mapped at all.

Sources: aerial photograph on Moneo's own project page (rafaelmoneo.com, image 0829-07, from the north-east over
Skeppsholmen), which shows the red gallery wing under grey pyramidal roofs, each with a square lantern on top, the
taller red ArkDes hall with a field of small skylights, and the drill hall beyond; Moneo's view along the lane (0829-11),
which shows the long red wall with the museum's name, the pyramids rising behind it and the lantern boxes; Wikimedia
Commons "Moderna museet, 2009.jpg" (the same wall) and "Moderna museet 2010.jpg" (one lantern: a louvred box on a
truncated zinc pyramid); the interior views on Moneo's page (walls, then a pyramidal ceiling up to the skylight);
the Esri and Bing aerial images for the plan and the 5.5 m pitch of the ArkDes skylights.

Published: the dates; 20,000 m2 for the Moderna Museet and 6,000 m2 for the architecture museum (Moneo's page).
Plan positions are OpenStreetMap's (outline, rooms, spine, drill hall and the south-east wings), checked against the
aerial images. Estimated from the photographs, measured from the low ground on the east side (the building steps down
the island's slope towards the water, so the lane on the west side is about 3 m higher): the spine 10.5 m; the gallery
walls to 11 m, each roof rising to a lantern whose base is a third of the room's short side, the roof 0.3 of the short
side high and the lantern 0.2 of it; the ArkDes hall 14 m with skylights to 15.8 m; the raised block over the entrance
hall 16 m. The drill hall (ridge 19 m) and the south-east wings keep OpenStreetMap's heights.

`along` runs south-east (bearing 142) down the length of the wing, parallel to Tyghuset; `out` runs south-west,
towards Tyghuset, so the lane wall is at out = 18.2 and the gallery fronts on the east side at out = -5 to -22.
The origin is the record's pin, which stands on the ArkDes hall in the middle of the complex.
"""

SPINE = 10.5        # the flat roofs: the spine along the lane and the links between the rooms
EAVE = 11.0         # the gallery walls
HALL = 14.0         # the ArkDes hall

# The gallery rooms, (along0, along1, out0, out1), as OpenStreetMap maps them.
ROOMS = [
    (-120.2, -104.0, 1.0, 18.2), (-110.8, -104.0, -5.4, 1.0), (-104.0, -90.8, -5.8, 7.3),
    (-104.0, -93.8, 7.3, 18.2), (-93.8, -83.1, 7.3, 18.2), (-90.9, -83.1, -5.9, 7.3),
    (-79.0, -63.0, -13.7, 3.6), (-78.9, -63.0, 3.5, 10.6), (-63.0, -52.5, -13.4, -3.1),
    (-63.0, -55.8, -3.1, 3.6), (-63.0, -55.8, 3.6, 10.6), (-55.9, -42.4, -3.1, 10.6),
    (-52.5, -42.3, -13.3, -3.1), (-38.1, -24.2, -2.1, 10.8), (-38.1, -24.2, -14.9, -2.0),
    (-38.1, -30.9, -22.5, -14.9), (-30.9, -17.6, -22.5, -14.9), (-24.3, -5.0, -8.5, 10.8),
    (-17.7, -5.0, -22.4, -8.4),
]


def draw(h):
    s = h.site(142)
    part = h.part
    outline = s.ring([
        (-120.1, 1.0), (-110.4, 1.0), (-110.8, -5.3), (-78.9, -5.9), (-79.0, -13.7), (-38.1, -13.1), (-37.9, -22.5),
        (0.9, -22.2), (0.8, -27.1), (8.5, -27.0), (3.8, -38.8), (38.3, -48.9), (40.4, -43.9), (63.0, -45.6),
        (63.5, -33.1), (90.2, -32.8), (102.5, -31.8), (103.1, -35.2), (99.7, -36.0), (101.5, -43.7), (146.2, -33.3),
        (142.3, -22.2), (134.3, -23.6), (133.1, -22.2), (118.3, -26.3), (121.7, -16.0), (104.7, -12.6),
        (104.8, -15.3), (100.3, -16.2), (101.4, -23.4), (90.2, -23.7), (90.4, 5.5), (99.8, 5.6), (99.7, 38.4),
        (78.5, 37.7), (78.2, 42.9), (65.2, 42.4), (65.2, 37.7), (45.6, 36.9), (46.3, 18.1), (42.0, 18.4),
        (-120.2, 18.2)])
    p = []
    # The spine along the lane, the links between the rooms and the low entrance block, flat.
    p.append(part(s.ring([
        (42.0, 18.4), (46.3, 18.1), (46.2, 21.7), (61.8, 21.7), (61.9, -30.7), (57.4, -30.5), (57.1, -36.8),
        (52.7, -36.5), (52.4, -40.5), (48.0, -40.3), (48.0, -41.2), (41.4, -41.3), (38.3, -48.9), (3.8, -38.8),
        (8.5, -27.0), (13.4, -26.6), (13.4, -33.4), (17.4, -33.5), (17.4, -35.2), (41.1, -35.1), (41.0, -0.6),
        (34.5, -0.6), (34.5, 7.0), (1.0, 4.9), (0.9, -22.2), (-5.0, -22.2), (-5.1, 10.8), (-38.1, 10.8),
        (-38.1, -13.1), (-42.3, -13.1), (-42.4, 10.6), (-78.9, 10.6), (-78.9, -5.9), (-83.1, -5.9),
        (-83.2, 18.2)]), 0, SPINE))
    p.append(part(s.box(-24.2, -17.6, -14.9, -8.4), 0, SPINE))
    p.append(part(s.ring([
        (61.9, -32.1), (63.5, -33.1), (63.0, -45.6), (40.4, -43.9), (41.4, -41.3), (48.0, -41.2), (48.0, -40.3),
        (52.4, -40.5), (52.7, -36.5), (57.1, -36.8), (57.4, -30.5), (61.9, -30.7)]), 0, SPINE))
    # The gallery rooms: walls, a roof rising to the lantern (drawn as the whole pyramid or hip, its top hidden in
    # the lantern), and the lantern box.
    for a0, a1, o0, o1 in ROOMS:
        la, lo = a1 - a0, o1 - o0
        short = min(la, lo)
        rise, lamp = 0.3 * short, min(0.2 * short, 3.2)
        full = rise / 0.68
        shape = 'pyramidal' if abs(la - lo) < 1.5 else 'hipped'
        p.append(part(s.box(a0, a1, o0, o1), 0, EAVE + full, full, shape))
        ka = la - 0.68 * short if la > lo + 1.5 else 0.32 * short
        ko = lo - 0.68 * short if lo > la + 1.5 else 0.32 * short
        ca, co = (a0 + a1) / 2, (o0 + o1) / 2
        p.append(part(s.box(ca - ka / 2, ca + ka / 2, co - ko / 2, co + ko / 2), EAVE + rise - 0.3, EAVE + rise + lamp))
    # The ArkDes hall, and its field of small pyramidal skylights on a 5.5 m pitch.
    p.append(part(s.ring([
        (8.5, -27.0), (0.8, -27.1), (1.0, 4.9), (34.5, 7.0), (34.5, -0.6), (41.0, -0.6), (41.1, -35.1),
        (17.4, -35.2), (17.4, -33.5), (13.4, -33.4), (13.4, -26.6)]), 0, HALL))
    for i in range(6):
        for j in range(6):
            a, o = 5.5 + 5.5 * i, 2.9 - 5.5 * j
            p.append(part(s.box(a - 2.2, a + 2.2, o - 2.2, o + 2.2), HALL, HALL + 1.8, 1.8, 'pyramidal'))
    # The raised block over the entrance hall.
    p.append(part(s.box(46.8, 59.8, -21.2, 4.5), 0, 16.0))
    # Exercishuset, the drill hall (ArkDes), on the mapped outline at the mapped height, split into its two roofs:
    # the hall running back from the parade ground, the front range along it, and the pedimented middle.
    p.append(part(s.box(61.8, 82.7, -33.0, 22.4), 0, 19.0, 3.0, 'gabled'))
    p.append(part(s.ring([(45.6, 36.9), (99.7, 38.4), (99.7, 22.4), (46.2, 21.7)]), 0, 19.0, 3.0, 'gabled'))
    p.append(part(s.box(66.0, 77.5, 28.0, 42.7), 0, 18.5, 2.5, "gabled"))
    # The low wings at the south-east end, as mapped.
    p.append(part(s.ring([(90.2, -23.7), (101.4, -23.4), (102.5, -31.8), (90.2, -32.8)]), 0, 13.0))
    p.append(part(s.ring([
        (101.4, -23.4), (100.3, -16.2), (104.8, -15.3), (104.7, -12.6), (121.7, -16.0), (117.8, -27.3),
        (117.0, -24.1), (104.1, -24.0), (104.5, -25.2), (101.8, -25.9)]), 0, 16.0))
    p.append(part(s.ring([
        (134.3, -23.6), (142.3, -22.2), (145.7, -31.9), (104.6, -41.3), (103.1, -35.2), (101.8, -25.9),
        (104.5, -25.2), (105.9, -31.0), (107.5, -30.6), (108.6, -34.7), (135.4, -28.7)]), 0, 14.0))
    p.append(part(s.ring([
        (108.6, -34.7), (107.5, -30.6), (105.9, -31.0), (104.1, -24.0), (117.0, -24.1), (119.0, -32.3)]), 0, 16.5))
    p.append(part(s.ring([
        (118.3, -26.3), (133.1, -22.2), (134.3, -23.6), (135.4, -28.7), (119.0, -32.3), (117.8, -27.3)]), 0, 16.5))
    p.append(part(s.ring([
        (146.2, -33.3), (101.5, -43.7), (99.7, -36.0), (103.1, -35.2), (104.6, -41.3), (145.7, -31.9)]), 0, 10.5))
    return {
        'o': [outline],
        'p': p,
        'v': 232,
        'g': [
            '.#...#...#.',
            '.#...#...#.',
            '###.###.###',
            '###########',
            '###########',
            '###########',
        ],
    }
