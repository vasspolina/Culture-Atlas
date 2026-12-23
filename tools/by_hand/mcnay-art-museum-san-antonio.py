"""McNay Art Museum, 6000 North New Braunfels Avenue, San Antonio: Marion Koogler McNay's house (Atlee B. and
Robert M. Ayres, 1927 to 1929, Spanish Colonial Revival, opened as a museum in 1954), the flat-roofed gallery wings
added round it, and the Jane and Arthur Stieren Center for Exhibitions (Jean-Paul Viguier, 2008, 45,000 sq ft),
which adjoins the house on the east.

The house is two storeys of white stucco under red tile hipped roofs, round a planted courtyard with a quatrefoil
pond. Its polygonal tower, a storey taller than the wings and topped by a tiled pyramid, stands at the south-west
corner, where the front faces the lawn and the fountain. North and west of it are later flat-roofed galleries (one
with an octagonal lantern), a tall tile-roofed gabled hall to the north, and a small octagonal tiled pavilion where
the house meets the Stieren Center. The Stieren Center is a long low box: a glass roof under white sun louvers, a
flat-roofed strip on the north, and a canopy along its south side over the sculpture terrace.

Sources: OpenStreetMap multipolygon relation 6283056 (outer way 422672294, three courts), which matches the Esri
World Imagery aerial to about a metre; positions here are read from it and from that aerial. Photographs seen:
Wikimedia Commons "McNayArtMuseum.jpg" (the tower and front from the south-west), "Mcnay front1 Nima", "Mcnay
front3 Nima", "McNay Viguier Nima" and "Nima3" (the Stieren entry, canopy and stone wall), "McNay courtyard Nima1".
Published: 24 rooms, 1927 to 1929, the Stieren Center's 45,000 sq ft (Wikipedia). Estimated: every height, from the
photographs (two storeys of about 4 m; the tower about 1.3 times the wing eaves) and from the aerial's shadows; which
later wing is which is not established, so they are drawn as massing only.

Frame: h.site(94.7) at the pin, the axis the whole complex is laid out on: `along` runs a little south of east,
`out` runs a little west of south (negative `out` is north). The pin stands on the front lawn, about 25 m south-west
of the house.
"""

BEARING = 94.7


def draw(h):
    s = h.site(BEARING)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def poly(pts, top, roof=0, shape='', base=0):
        p.append(part(s.ring(pts), base, top, roof, shape))

    # The house (1927-29): tile hipped ranges round the courtyard.
    box(11, 31, -31, -17.5, 10.5, 2.5, 'hipped')                                      # south range, the front
    box(31, 37.2, -29, -19.5, 8.5, 2, 'hipped')                                        # lower east end of it
    box(37.2, 45.5, -24.3, -18, 9.5, 3, 'pyramidal')                                   # small square pavilion
    poly([(3, -45), (12, -45), (9.5, -40.7), (16, -31), (4, -31)], 10.5, 2.5, 'hipped')  # west range
    poly([(13, -51.4), (39, -51.4), (39, -46), (17.5, -46)], 9, 2, 'hipped')           # north range
    p.append(part(s.circle(9.5, -26.3, 3.8, 8), 0, 14, 2.5, 'pyramidal'))              # the corner tower
    box(45.5, 60, -30.5, -19, 5)                                                       # single-storey east rooms

    # Later gallery wings west and north (flat roofs).
    poly([(-13.2, -54.6), (-5.6, -62), (8, -50), (0, -43.6)], 5.5)                      # west diagonal wing
    box(-10.4, 4.1, -43.8, -34.6, 5)                                                   # south-west gallery
    box(-14.9, 9.4, -83.6, -71.4, 6.5)                                                 # north-west block
    p.append(part(s.circle(0.1, -74.7, 5.2, 8), 6.5, 9))                               # its octagonal lantern
    box(-5.6, 9.4, -71.4, -62, 5)
    box(9.4, 36.4, -81, -71.5, 6)                                                      # north strip
    box(18.3, 30.2, -67.7, -50.4, 5.5)                                                 # between the two light courts
    box(36.5, 56.3, -76.4, -65.6, 6)
    box(29.1, 55.9, -65.6, -51.4, 5)
    box(55.9, 77.5, -96.6, -60, 12.5, 4.5, 'gabled')                                   # tall tile-roofed hall to the north
    p.append(part(s.circle(66, -53, 4.9, 8), 0, 9, 3, 'pyramidal'))                    # octagonal tiled pavilion
    box(60, 72, -47, -31, 6.5)                                                         # east range, the link to the Stieren Center

    # The Stieren Center (Viguier, 2008).
    box(77.5, 143.8, -50, -31, 9.5)                                                    # galleries
    box(77.5, 143.8, -51.5, -39.5, 11, base=9.5)                                       # glass roof under sun louvers
    poly([(77.5, -66.5), (121.2, -66.5), (121.2, -61.7), (143.7, -61.7), (143.7, -50), (77.5, -50)], 7)  # north strip
    box(84, 144.4, -31, -25.5, 8.2, base=7.5)                                          # canopy over the south terrace

    outline = [(15.6, -19.1), (12.3, -22.6), (11.6, -21.8), (8.6, -21.8), (6.3, -24.1), (6.4, -26.9), (7.2, -27.7),
               (4.2, -30.6), (4.2, -33.9), (-9.2, -33.8), (-9.2, -43.6), (-5.6, -43.6), (-5.6, -46.8), (-13.2, -54.6),
               (-5.6, -62.0), (-5.7, -67.8), (-8.0, -70.0), (-7.9, -71.5), (-14.8, -71.4), (-14.9, -83.6), (9.4, -83.6),
               (9.4, -81.0), (36.4, -81.2), (36.4, -71.5), (37.4, -71.5), (37.3, -76.2), (55.9, -76.3), (55.8, -96.6),
               (70.8, -96.6), (70.8, -94.4), (73.7, -94.5), (73.6, -92.8), (77.5, -92.9), (77.5, -66.4), (121.2, -66.6),
               (121.2, -61.6), (143.7, -61.8), (143.8, -31.2), (144.4, -31.2), (144.4, -25.5), (84, -25.5), (84, -30.9),
               (64.3, -30.9), (61.0, -27.6), (61.0, -22.9), (49.4, -22.8), (49.4, -19.5), (45.2, -19.5), (45.5, -18),
               (38.2, -18.0), (38.1, -17.5), (19.7, -17.2), (19.7, -19.2)]
    # Its mark: the front, the tiled corner tower over the two-storey wing, and the long low Stieren box.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '##.##......',
            '#####......',
            '##.######..',
            '##.#.#.#...',
            '#########..',
            '#########..',
            '###########',
            '###########']
    # From the lawn to the south-west, looking north-east at the tower and the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 25, 'g': mark}
