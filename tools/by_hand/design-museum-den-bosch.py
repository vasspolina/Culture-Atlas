"""Design Museum Den Bosch (until 2018 the Stedelijk Museum 's-Hertogenbosch), De Mortel 4, 's-Hertogenbosch: the
museum's own building in the Museumkwartier by Hubert-Jan Henket (BiermanHenket architecten), built 2011-2013 and
opened in May 2013. At its north end it meets the former Provinciale Griffie of Het Noordbrabants Museum, which is
drawn in het-noordbrabants-museum.py and not here; the two BAG footprints share that edge without overlapping.

A glazed ground floor carries closed volumes clad in green textured glass that turn with the bend of De Mortel; at
the south-west corner the upper volume overhangs the glazed entrance hall. A lower front volume (about 12 m) lines the
street, and the top-floor gallery block (about 17 m, saw-tooth roof lights) rises behind it in the north half. A low
one-storey strip runs along the east side, towards the palace garden.

Sources: OpenStreetMap way 268338894 (the BAG footprint, pand 0796100000433257, start 2013), used as the outline; the
3D BAG (v2025-09) LoD 1.3 and LoD 2.2 models of that pand, from which every roof face below is taken (heights above
the ground at 5.6 m NAP: entrance block 10.4 m, south and street volumes 11.4 to 12.6 m, gallery block 16.6 to 17.1 m,
roof lights to 18.9 m, east strip 4.2 m); photographs on Wikimedia Commons ("Stedelijk Museum 's-Hertogenbosch
DSCF1199.JPG" and "Museumkwartier, Bierman Henket architecten, foto- Joep Jacobs (14057447618) (2).jpg", both the
entrance corner on De Mortel); Esri World Imagery for the roof plan; nl.wikipedia for architect and dates.
Estimated: the glazed ground floor under the overhang (5 m high, set back 3 m from the south edge), read from the two
photographs; the roof lights drawn as single-pitch strips (their pitch direction is not drawn).

`along` runs north, `out` runs east (bearing 0); the origin is the pin, which stands inside the south part of the
building. Rings below are (along, out), read from the 3D BAG roof faces.
"""

LOW_EAST = [(-15.3, 19.7), (-14.0, 22.9), (23.3, 8.0), (23.0, 6.8), (18.8, 8.1), (-3.9, 15.4),
            (-4.4, 13.9), (-15.0, 16.3), (-13.9, 19.1)]

ENTRANCE = [(-7.7, 1.8), (4.2, -2.4), (2.0, -3.7), (-21.8, 1.3), (-19.0, 14.3), (-17.5, 15.3),
            (-18.2, 12.5), (-8.1, 9.3), (-8.0, 9.6), (-7.0, 13.1), (-6.1, 12.9), (-6.4, 12.4),
            (-5.6, 7.5), (-6.3, 7.4), (-6.5, 5.1)]

SOUTH_EAST = [(4.2, -2.4), (-7.7, 1.8), (-6.5, 5.1), (-6.3, 7.4), (-5.6, 7.5), (-6.4, 12.4),
              (-6.1, 12.9), (-7.0, 13.1), (-8.0, 9.6), (-8.1, 9.3), (-18.2, 12.5), (-17.5, 15.3),
              (-19.0, 14.3), (-18.6, 16.5), (-18.3, 16.4), (-18.2, 16.6), (-15.2, 16.0), (-15.0, 16.3),
              (-4.4, 13.9), (-4.7, 12.9), (-4.0, 12.7), (-3.9, 11.9), (-4.7, 9.9), (-3.5, 9.2),
              (-3.1, 6.4), (-1.5, 5.8), (0.8, 12.3), (2.9, 11.4), (0.9, 4.9), (2.7, 4.3),
              (4.9, 9.9), (5.1, 9.8), (7.1, 10.1), (5.4, 3.7), (7.0, 3.0), (9.2, 8.5),
              (11.3, 7.9), (9.8, 2.4), (11.5, 1.3), (13.3, 7.2), (15.5, 6.5), (15.6, 4.5),
              (16.1, 4.1), (13.0, -0.5), (10.3, -4.5)]

SOUTH_NOTCH = [(4.2, -2.4), (10.3, -4.5), (9.7, -5.3), (2.0, -3.7)]

WEST_STRIP = [(10.3, -4.5), (13.0, -0.5), (18.5, -3.8), (19.7, -4.6), (19.8, -4.5), (25.6, -8.0),
              (25.3, -8.8), (28.3, -10.4), (28.3, -10.5), (13.5, -5.7), (13.4, -6.1), (9.7, -5.3)]

EAST_STRIP = [(-3.1, 6.4), (-3.5, 9.2), (-4.7, 9.9), (-3.9, 11.9), (-4.0, 12.7), (-4.7, 12.9),
              (-4.4, 13.9), (-3.9, 15.4), (18.8, 8.1), (16.1, 4.1), (15.6, 4.5), (15.5, 6.5),
              (13.3, 7.2), (11.3, 7.9), (9.2, 8.5), (7.0, 3.0), (5.4, 3.7), (7.1, 10.1),
              (5.1, 9.8), (4.9, 9.9), (2.7, 4.3), (0.9, 4.9), (2.9, 11.4), (0.8, 12.3),
              (-1.5, 5.8)]

EAST_BOX = [(9.8, 2.4), (11.3, 7.9), (13.3, 7.2), (11.5, 1.3)]

GALLERY = [(13.0, -0.5), (18.8, 8.1), (23.0, 6.8), (23.3, 8.0), (42.9, 0.1), (52.0, -3.6),
           (52.2, -2.8), (53.1, -3.1), (58.5, -5.2), (48.7, -21.6), (47.9, -21.1), (47.9, -21.2),
           (41.1, -17.5), (40.1, -16.9), (40.0, -17.1), (37.4, -15.5), (37.4, -15.4), (35.1, -14.2),
           (29.9, -11.0), (28.7, -10.7), (28.3, -10.4), (25.3, -8.8), (25.6, -8.0), (19.8, -4.5),
           (19.7, -4.6), (18.5, -3.8)]

SKYLIGHTS = [
    [(23.1, -4.5), (25.8, 3.9), (28.5, 3.2), (28.4, 3.0), (25.7, -5.6)],
    [(26.0, -6.7), (26.2, -5.9), (26.1, -5.8), (25.7, -5.6), (28.4, 3.0), (29.0, 2.9), (30.4, 2.5), (32.1, 1.2), (29.3, -7.4)],
    [(32.1, 1.2), (32.3, 1.7), (32.4, 1.7), (35.5, 0.9), (32.2, -9.5), (29.8, -8.4), (29.1, -8.1), (29.3, -7.4)],
    [(34.1, -10.6), (33.6, -11.0), (33.0, -9.8), (32.2, -9.5), (35.5, 0.9), (35.8, 0.9), (36.2, 0.8), (36.7, 0.7), (38.8, -0.3), (35.2, -11.3)],
    [(35.2, -11.4), (35.2, -11.3), (38.8, -0.3), (41.8, -1.7), (38.2, -13.0), (36.5, -12.0), (35.8, -11.8)],
    [(41.9, -1.4), (42.3, -1.4), (45.3, -2.5), (41.8, -13.7), (41.0, -14.1), (40.7, -14.8), (38.0, -13.5), (38.2, -13.0), (41.8, -1.7)],
]
# The OpenStreetMap / BAG footprint, [lon, lat].
OUTLINE = [[5.3038469, 51.6861748], [5.3039765, 51.6862232], [5.3040918, 51.6862663], [5.304122, 51.6862177],
           [5.3041264, 51.6862098], [5.3041151, 51.6862073], [5.3041692, 51.6861257], [5.304182, 51.6861058],
           [5.3041884, 51.686096], [5.3042102, 51.6860623], [5.3044996, 51.6856149], [5.3044531, 51.685603],
           [5.3044444, 51.685616], [5.3043989, 51.6856043], [5.3044091, 51.6855739], [5.3042026, 51.6855471],
           [5.3041858, 51.6855449], [5.3040793, 51.6858608], [5.3040848, 51.6858616], [5.3040146, 51.6859948],
           [5.304007, 51.6860092], [5.3039962, 51.6860205], [5.3039684, 51.6860492], [5.3038469, 51.6861748]]

# The south edge, (along, out) of its two ends; the entrance hall stands 3 m back from it under the overhang.
SOUTH = ((-21.8, 1.3), (-18.6, 16.5))


def clip(ring, keep_north, setback=3.0):
    """The part of a ring north (keep_north) or south of a line parallel to the south edge, `setback` m in."""
    (a0, o0), (a1, o1) = SOUTH
    da, do = a1 - a0, o1 - o0
    ln = (da * da + do * do) ** 0.5
    na, no = do / ln, -da / ln                     # the normal pointing into the building
    c = na * a0 + no * o0 + setback
    sgn = 1 if keep_north else -1
    res = []
    for i in range(len(ring)):
        p, q = ring[i], ring[(i + 1) % len(ring)]
        sp = sgn * (na * p[0] + no * p[1] - c)
        sq = sgn * (na * q[0] + no * q[1] - c)
        if sp >= 0:
            res.append(p)
        if (sp >= 0) != (sq >= 0):
            t = sp / (sp - sq)
            res.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return res


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    # The entrance block and the south volume: glazed hall on the ground, the overhang above it at the south edge.
    for ring, top in ((ENTRANCE, 10.4), (SOUTH_EAST, 11.7)):
        p.append(part(s.ring(clip(ring, True)), 0, top))
        p.append(part(s.ring(clip(ring, False)), 5.0, top))
    # The other parts of the lower volume, as the 3D BAG roof faces.
    p.append(part(s.ring(SOUTH_NOTCH), 0, 11.4))
    p.append(part(s.ring(WEST_STRIP), 0, 12.5))
    p.append(part(s.ring(EAST_STRIP), 0, 12.5))
    p.append(part(s.ring(EAST_BOX), 0, 12.6))
    # The low strip along the garden side.
    p.append(part(s.ring(LOW_EAST), 0, 4.2))
    # The top-floor gallery block and its saw-tooth roof lights.
    p.append(part(s.ring(GALLERY), 0, 16.9))
    for ring in SKYLIGHTS:
        p.append(part(s.ring(ring), 16.9, 18.9, 2.0, 'skillion'))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 50,
        'g': [
            '..#########',
            '.##########',
            '###########',
            '###########',
            '###########',
            '.......####',
            '.#.#.#.#.##',
            '.#.#.#.#.##',
            '.#########.',
        ],
    }
