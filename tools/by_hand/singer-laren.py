"""Singer Laren, Oude Drift 1, Laren: the villa De Wilde Zwanen (1911, built for William and Anna Singer), the museum
and concert hall added around it by Wouter Hamdorff (from 1953, opened 1956), the theatre and entrance foyer by krft
(competition 2012, opened 2017) and the Nardinc wing by Bedaux de Brouwer (opened March 2022).

The complex is one BAG building (pand 0417100000007180), outlined as one ring in OpenStreetMap with no heights, so it
is drawn here. The massing comes from the 3D BAG (v2025-09, AHN5 point cloud of 2023), whose LoD 1.3 and LoD 2.2
models of this pand were read for every height below, and from photographs on Wikimedia Commons ("Een nieuw Singer
Laren.jpg": the theatre from Oude Drift; "Singer Museum, Laren (1).jpg": the villa and the theatre from the garden;
"Singer - Laren - 48871971013.jpg": the garden side of the galleries; "Museum Singer Laren.JPG": the old Oude Drift
front before 2017). The pieces:
  - the gallery wing along Hein Keverweg, about 25 m wide and 75 m long, low brick with pitched tiled roofs on its
    long sides and skylight bands between; its north half reaches about 9 m, its south half about 8 m;
  - at its south end a lower flat-roofed block (about 6.5 m) running south-east;
  - the villa at the corner of the L, two storeys under steep (44 degree) tiled hipped roofs, ridges at about 11 m;
  - the flat foyer of 2017 (about 7 m) joining the villa to the theatre along Oude Drift;
  - the theatre: a brick hall block at 12.3 m and its fly tower at 17.5 m, standing on the foyer plinth.
Measured (3D BAG, above the ground at 7.3 m NAP): fly tower 17.5 m, hall 12.3 m, the strip north of the hall 8.6 m,
foyer about 7.0 m, villa ridges 10.8 to 11.0 m with eaves about 6.5 m, gallery roofs 4 to 9 m. Simplified, and so
estimated: each gallery half as one block with one roof form, the villa as two hipped blocks, one plinth height for
the foyer and the low band south of the theatre (5.4 m in the model). Left out: a small steep element 11.7 m high at
the south-east block (14 square metres, not seen in any photograph) and the villa's chimneys.

`along` runs north by a little west (bearing 352), with the gallery wing; `out` runs east by a little north (82),
towards the theatre. The origin is the pin, which stands inside the gallery wing about 20 m from the footprint's
centre: on the building. Plan positions are read from the BAG footprint (the OpenStreetMap ring) in this frame.
"""

# The BAG footprint, simplified (along, out).
OUTLINE = [(26.5, -13.1), (-11.2, -13.0), (-22.5, -13.1), (-30.0, -12.2), (-42.8, -12.1), (-49.1, -12.1),
           (-51.0, -8.0), (-58.6, -9.6), (-60.5, -0.5), (-64.0, 15.9), (-66.2, 26.5), (-53.3, 34.7), (-48.5, 12.4),
           (-23.1, 12.4), (-12.6, 12.4), (16.9, 12.1), (16.9, 18.6), (16.3, 25.0), (10.2, 25.9), (8.4, 28.3),
           (9.6, 34.3), (10.3, 38.0), (13.0, 38.6), (17.1, 37.9), (18.0, 44.3), (17.9, 47.0), (16.7, 49.2),
           (13.4, 50.5), (8.7, 53.0), (5.1, 54.0), (2.7, 55.1), (1.5, 89.9), (6.8, 89.9), (21.3, 83.7), (45.0, 73.7),
           (32.0, 42.3), (29.2, 43.5), (27.4, 32.7), (30.3, 32.7), (33.0, 30.8), (33.0, 25.8), (30.3, 25.9),
           (30.3, 21.9), (33.4, 21.9), (33.4, 10.4), (31.7, 3.5), (33.3, 1.6), (26.5, 1.6)]

# The theatre, from the 3D BAG LoD 1.3 (along, out).
HALL = [(14.5, 55.6), (16.3, 60.1), (16.8, 61.2), (17.5, 62.9), (18.0, 64.1), (23.8, 78.1), (20.1, 79.8),
        (20.1, 81.4), (21.3, 83.7), (27.7, 81.0), (25.3, 76.1), (40.9, 69.1), (32.0, 48.2)]
FLY = [(16.3, 60.1), (14.5, 55.6), (2.9, 60.5), (12.7, 82.9), (23.8, 78.1), (18.0, 64.1), (16.8, 61.2)]
NORTH_STRIP = [(27.7, 81.0), (45.0, 73.7), (40.9, 63.8), (38.5, 63.4), (40.9, 69.1), (25.3, 76.1)]


def clip_out(ring, o_min):
    """The part of a ring with out >= o_min (one half-plane, Sutherland-Hodgman)."""
    res = []
    n = len(ring)
    for i in range(n):
        p, q = ring[i], ring[(i + 1) % n]
        pin, qin = p[1] >= o_min, q[1] >= o_min
        if pin:
            res.append(p)
        if pin != qin:
            t = (o_min - p[1]) / (q[1] - p[1])
            res.append((p[0] + t * (q[0] - p[0]), o_min))
    return res


def draw(h):
    s = h.site(352)
    part = h.part
    p = []
    # The gallery wing along Hein Keverweg: north half (pitched sides, skylight bands), south half (lower).
    p.append(part(s.box(-10, 26.5, -13, 12.4), 0, 9.0, 4.5, 'mansard'))
    p.append(part(s.box(-49, -10, -13, 12.4), 0, 8.0, 3.0, 'hipped'))
    # The flat block at its south end.
    p.append(part(s.ring([(-49.1, -12.1), (-51.0, -8.0), (-58.6, -9.6), (-60.5, -0.5), (-64.0, 15.9),
                          (-66.2, 26.5), (-53.3, 34.7), (-48.5, 12.4)]), 0, 6.5))
    # The link north of the courtyard, along Oude Drift, and the low piece in the corner of the courtyard.
    p.append(part(s.box(26.5, 33.3, 1.6, 17), 0, 9.0, 3.0, 'gabled'))
    p.append(part(s.box(16.9, 26.5, 12.1, 17), 0, 6.4))
    # The villa De Wilde Zwanen: the main block and its south projection to the garden.
    p.append(part(s.box(16.9, 32.5, 17, 31), 0, 11.0, 4.5, 'hipped'))
    p.append(part(s.box(9.5, 21.9, 25.9, 37.5), 0, 10.6, 4.1, 'hipped'))
    # The foyer and theatre plinth (2017), everything east of the villa.
    p.append(part(s.ring(clip_out(OUTLINE, 36.0)), 0, 7.0))
    # The strip north of the hall, the hall and the fly tower.
    p.append(part(s.ring(NORTH_STRIP), 0, 8.6))
    p.append(part(s.ring(HALL), 0, 12.3))
    p.append(part(s.ring(FLY), 0, 17.5))
    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 160,
        'g': [
            '####.......',
            '####.......',
            '#######....',
            '#######..#.',
            '#######.###',
            '###########',
            '###########',
            '###########',
        ],
    }
