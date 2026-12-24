"""Vietnam Military History Museum, Km 6+500 Thang Long Avenue, Nam Tu Liem, Hanoi (design director Trinh Viet A;
opened 1 November 2024).

The new museum, not the old one at 28A Dien Bien Phu. The main building is a bow in plan, its hollow side to the south,
round a square on the Thang Long Avenue axis; in the square stands the Victory Tower, the bow's arrow. The building
steps down from a tall colonnaded middle facing the square to lower blocks at the two ends and a one-storey band at the
back; each block carries a thin cantilevered roof slab. Sources: the press reports (overall height 35.8 m, four
storeys over a semi-basement, 23,198 m2 built area, 64,640 m2 of floor; the tower 45 m, 1945) and the Nhan Dan feature
"Bao tang Lich su Quan su Viet Nam" (special.nhandan.vn): a drone view from straight above, an oblique drone view from
the south-west across the square, a photograph of the colonnade from the square and the architect's front rendering.

OpenStreetMap maps it well: the outline "Nha chinh" (23,256 m2, matching the published area) and four concentric parts
at 8.95, 17.9, 26.85 and 35.8 m, which agree with the photographs (tallest in the middle on the square, stepping down
to the ends and the back). Those rings are kept as they are, below in metres east and north of the pin. Added here: the
whole outline as a plinth to 8.95 m (it fills slivers between the parts), the roof slab overhanging the middle
colonnade (about 4.5 m, estimated from the photographs) and the Victory Tower at the OpenStreetMap node "Thap Chien
thang" (height 45 m published; plinth about 14 m across and a star-shaped shaft tapering from about 7 m to 3 m,
estimated from the drone views). The building's axis runs at a bearing of 13 degrees, square to the avenue; the camera
looks along it, from the square at the colonnade.

The frame stays at the record's former pin (21.011587, 105.754706), which the offsets below are measured from; the pin
itself now sits on the building.
"""

import math

# OpenStreetMap ways, metres east and north of the pin (21.011587, 105.754706).
NHA_CHINH = [(-192.9, -110.7), (-176.3, -125.0), (-167.3, -114.2), (-161.2, -107.2), (-149.6, -121.6), (-140.4, -116.0),
             (-135.2, -113.1), (-126.9, -130.6), (-113.4, -126.0), (-98.8, -123.3), (-86.3, -121.9), (-73.1, -122.1),
             (-66.0, -123.2), (-56.5, -124.7), (-48.3, -127.3), (-46.2, -128.0), (-34.7, -132.6), (-22.1, -139.0),
             (-11.7, -145.5), (-1.6, -153.3), (7.3, -162.3), (23.4, -153.0), (30.6, -168.3), (49.0, -161.0),
             (54.7, -177.4), (73.5, -172.1), (69.9, -156.7), (63.9, -139.7), (57.0, -125.9), (48.8, -113.9),
             (65.5, -102.1), (68.6, -99.9), (70.6, -98.6), (66.6, -92.8), (64.2, -89.3), (57.5, -81.6), (54.8, -78.4),
             (42.0, -65.3), (27.0, -52.7), (9.5, -41.9), (-9.3, -33.1), (-26.0, -27.6), (-31.0, -26.1), (-36.6, -24.8),
             (-51.7, -22.5), (-72.7, -21.2), (-91.8, -22.1), (-111.9, -24.8), (-131.2, -30.9), (-138.0, -33.7),
             (-147.4, -37.6), (-151.7, -40.0), (-161.1, -45.3), (-159.3, -48.7), (-158.3, -50.6), (-148.7, -69.1),
             (-162.5, -79.1), (-174.7, -90.0), (-184.7, -100.5)]
# The back band, one storey (way 1329826253).
BACK = [(-138.6, -45.4), (-132.6, -60.1), (-148.7, -69.1), (-158.3, -50.6), (-159.3, -48.7), (-161.1, -45.3),
        (-151.7, -40.0), (-147.4, -37.6), (-138.0, -33.7), (-131.2, -30.9), (-111.9, -24.8), (-91.8, -22.1),
        (-72.7, -21.2), (-51.7, -22.5), (-36.6, -24.8), (-31.0, -26.1), (-26.0, -27.6), (-9.3, -33.1), (9.5, -41.9),
        (27.0, -52.7), (42.0, -65.3), (54.8, -78.4), (57.5, -81.6), (64.2, -89.3), (66.6, -92.8), (70.6, -98.6),
        (68.6, -99.9), (65.5, -102.1), (48.8, -113.9), (35.1, -98.4), (47.0, -88.3), (35.9, -76.5), (17.9, -61.7),
        (3.1, -52.1), (-8.3, -46.5), (-21.3, -40.9), (-32.6, -37.3), (-44.5, -34.5), (-57.6, -33.0), (-71.3, -32.7),
        (-83.1, -32.7), (-96.9, -33.9), (-108.4, -35.8), (-120.7, -38.9)]
# The two-storey band, which runs out to both ends of the bow (way 1329826233).
ENDS = [(49.0, -161.0), (54.7, -177.4), (73.5, -172.1), (69.9, -156.7), (63.9, -139.7), (57.0, -125.9), (48.8, -113.9),
        (35.1, -98.4), (47.0, -88.3), (35.9, -76.5), (17.9, -61.7), (3.1, -52.1), (-8.3, -46.5), (-21.3, -40.9),
        (-32.6, -37.3), (-44.5, -34.5), (-57.6, -33.0), (-71.3, -32.7), (-83.1, -32.7), (-96.9, -33.9), (-108.4, -35.8),
        (-120.7, -38.9), (-138.6, -45.4), (-132.6, -60.1), (-148.7, -69.1), (-162.5, -79.1), (-174.7, -90.0),
        (-184.7, -100.5), (-192.9, -110.7), (-176.3, -125.0), (-167.3, -114.2), (-161.2, -107.2), (-166.1, -101.6),
        (-158.2, -95.1), (-147.4, -87.7), (-135.9, -81.0), (-127.4, -76.8), (-117.9, -73.1), (-121.7, -62.1),
        (-106.5, -57.2), (-86.6, -54.0), (-65.0, -53.5), (-41.8, -56.6), (-19.5, -64.3), (0.3, -75.0), (16.7, -85.8),
        (27.3, -94.9), (17.3, -104.6), (26.7, -113.6), (35.4, -126.2), (43.8, -141.4), (51.3, -160.1)]
# The three-storey band (way 1329826235).
MIDDLE = [(-161.2, -107.2), (-149.6, -121.6), (-140.4, -116.0), (-135.2, -113.1), (-137.8, -108.4), (-128.0, -102.7),
          (-117.7, -97.8), (-106.1, -93.4), (-110.7, -80.6), (-98.2, -76.8), (-82.7, -75.0), (-63.1, -75.5),
          (-47.3, -78.0), (-34.3, -81.2), (-21.6, -86.2), (-13.4, -90.5), (0.2, -98.7), (9.6, -106.4), (1.3, -116.3),
          (11.2, -126.2), (19.4, -134.7), (25.3, -142.2), (29.3, -149.7), (23.4, -153.0), (30.6, -168.3), (49.0, -161.0),
          (51.3, -160.1), (43.8, -141.4), (35.4, -126.2), (26.7, -113.6), (17.3, -104.6), (27.3, -94.9), (16.7, -85.8),
          (0.3, -75.0), (-19.5, -64.3), (-41.8, -56.6), (-65.0, -53.5), (-86.6, -54.0), (-106.5, -57.2),
          (-121.7, -62.1), (-117.9, -73.1), (-127.4, -76.8), (-135.9, -81.0), (-147.4, -87.7), (-158.2, -95.1),
          (-166.1, -101.6)]
# The four-storey middle with the colonnade on the square (way 1329826234).
TOP = [(1.3, -116.3), (11.2, -126.2), (19.4, -134.7), (25.3, -142.2), (29.3, -149.7), (23.4, -153.0), (7.3, -162.3),
       (-1.6, -153.3), (-11.7, -145.5), (-22.1, -139.0), (-34.7, -132.6), (-46.2, -128.0), (-48.3, -127.3),
       (-56.5, -124.7), (-66.0, -123.2), (-73.1, -122.1), (-86.3, -121.9), (-98.8, -123.3), (-113.4, -126.0),
       (-126.9, -130.6), (-135.2, -113.1), (-137.8, -108.4), (-128.0, -102.7), (-117.7, -97.8), (-106.1, -93.4),
       (-110.7, -80.6), (-98.2, -76.8), (-82.7, -75.0), (-63.1, -75.5), (-47.3, -78.0), (-34.3, -81.2), (-21.6, -86.2),
       (-13.4, -90.5), (0.2, -98.7), (9.6, -106.4)]


def draw(h):
    # along = east, out = south, from the pin; a point (east, north) is (east, -north) here.
    s = h.site(90, 21.011587, 105.754706)
    part = h.part

    def en(pts):
        return s.ring([(e, -n) for e, n in pts])

    p = [part(en(NHA_CHINH), 0, 8.95),
         part(en(BACK), 0, 8.95),
         part(en(ENDS), 0, 17.9),
         part(en(MIDDLE), 0, 26.85),
         part(en(TOP), 0, 35.8)]
    # The roof slab over the colonnade: the front is an arc (centre 83 m west and 243 m south of the pin, radius 121 m).
    p.append(part(s.arc(-83.2, 243.5, 116.8, 122.6, -111, -42, 30), 34.4, 35.8))
    # The Victory Tower in the square: a pentagonal plinth, then a five-pointed star in section, tapering, its top cut.
    ta, to = -77.0, 217.0

    def star(r, rot=-90):
        pts = []
        for i in range(10):
            rr = r if i % 2 == 0 else r * 0.55
            t = math.radians(rot + 36 * i)
            pts.append((ta + rr * math.cos(t), to + rr * math.sin(t)))
        return s.ring(pts)

    def pent(r):
        return s.ring([(ta + r * math.cos(math.radians(-90 + 72 * i)), to + r * math.sin(math.radians(-90 + 72 * i)))
                       for i in range(5)])
    p.append(part(pent(8.0), 0, 0.8))
    p.append(part(pent(6.5), 0.8, 1.6))
    z, levels = 1.6, [(4.2, 9.0), (3.8, 9.0), (3.4, 9.0), (3.0, 8.0), (2.6, 5.4)]
    for r, dz in levels:
        p.append(part(star(r), z, z + dz))
        z += dz
    p.append(part(star(2.2), z, 45.0, 45.0 - z, 'pyramidal'))
    o = [en(NHA_CHINH)]
    # Its mark: the stepped bow seen from the square, the colonnade in the middle and the tower standing in front.
    mark = ['.....#.....',
            '.....#.....',
            '...##.##...',
            '...#.#.#...',
            '.####.####.',
            '.#.#.#.#.#.',
            '####.#.####',
            '#.#.###.#.#',
            '###########']
    return {'o': o, 'p': p, 'v': 13, 'g': mark}
