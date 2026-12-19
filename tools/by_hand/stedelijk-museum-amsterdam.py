"""Stedelijk Museum Amsterdam, Museumplein (A. W. Weissman, 1891-1895; extension by Benthem Crouwel, 2004-2012).

Two buildings in one. Weissman's red-brick museum on the Paulus Potterstraat is a long two-storey block with a slate
roof, a pavilion with a steep roof at each of its four corners and a tower over the middle of the street front. Behind
it, toward the Museumplein, Benthem Crouwel's white "bathtub": a smooth volume whose sides draw in toward the bottom,
lifted over a glass ground floor, under one thin flat roof that runs out far over the entrance square and over the
glass hall that joins it to the old building. The black box beside the square end of the tub belongs to the 2012 work.

Sources: OpenStreetMap (read 19 Dec 2026): the museum's outline (way 44508819), the parts of the old building (the
corner pavilions at 24 m with 10 m roofs, the middle tower at 28 m with a 14 m roof, the body at 14 m), the tub at
17 m, its roof plate and the black box at 17 m (way 754299891); photographs on Wikimedia Commons ("Amsterdam -
Museumplein - View on Stedelijk Museum from Van Gogh Museum.jpg", "Stedelijk Museum Amsterdam 2017.jpg", "Stedelijk
Museum Amsterdam 2017 2.jpg", "Stedelijk Museum Amsterdam 7173 HDR.jpg", "Stedelijk museum, badkuip, foto 1.JPG",
"Amsterdam - Paulus Potterstraat 13 Stedelijk.JPG", "Amsterdam - Stedelijk Museum - Benthem Crouwel Wing 2012 - ICE
Perspective.jpg", "Stedelijk Museum Amsterdam.jpg"). No heights are published; those above are OpenStreetMap's, and
the photographs agree with them (the tub's roof stands a little over the old cornice, level with the black box; the
pavilion roofs rise above it). Estimated from the photographs: the old slate roof (14 to 18 m), the glass ground
floor (5 m), the tub's drawn-in underside, the glass hall between old and new (15 m), the roof plate's thickness
(15 to 17 m) and the lantern on the middle tower.

The old building's parts are those OpenStreetMap maps, in metres east and north of the pin (which sits inside the old
building, by the middle tower). The new wing is laid out in a frame that runs with the building: `along` toward the
east-north-east (bearing 66.3, the line of the Paulus Potterstraat front), `out` square to it toward the Museumplein.
The old building's back wall is at out -3, the tub runs from out 7 to 26, the roof plate's edge over the square is
at out 38. The Van Gogh Museum, drawn on its own, stands 20 m east of the NE end and is not touched.
"""

# OpenStreetMap's outline of the museum (way 44508819), metres east and north of the pin.
OUTLINE = [(43.9, 22.5), (59.5, -15.4), (14.0, -35.5), (-31.6, -55.4), (-47.9, -17.7), (-49.3, -14.6), (-49.6, -14.7),
           (-51.3, -10.8), (-51.0, -10.7), (-52.3, -7.6), (-50.4, -6.8), (-56.4, 7.7), (-58.5, 6.8), (-59.9, 10.0),
           (-60.2, 9.9), (-60.4, 10.3), (-61.8, 13.6), (-61.6, 13.7), (-62.9, 16.9), (-59.8, 18.4), (-59.9, 18.6),
           (-56.1, 20.3), (-56.0, 20.0), (-52.8, 21.4), (-51.3, 17.7), (-29.6, 27.3), (-32.0, 33.0), (-24.3, 36.4),
           (-24.7, 37.2), (-12.2, 42.6), (-11.9, 41.9), (-4.2, 45.3), (-1.6, 39.4), (20.2, 49.0), (18.4, 52.8),
           (21.5, 54.2), (21.4, 54.4), (25.2, 56.1), (25.3, 55.8), (28.5, 57.2), (29.9, 54.1), (30.2, 54.2),
           (31.9, 50.5), (31.6, 50.3), (33.0, 47.2), (31.0, 46.3), (37.6, 31.7), (39.4, 32.5), (40.9, 29.2),
           (41.1, 29.4), (42.8, 25.6), (42.5, 25.5)]
# Weissman's building, as OpenStreetMap maps it.
OLD = [(-59.2, 14.2), (28.4, 52.5), (41.4, 21.3), (-46.2, -17.0)]          # the body, to the cornice
MIDDLE = [(-32.0, 33.1), (-4.2, 45.3), (15.8, -0.9), (-12.0, -13.1)]       # the middle range, street to new wing
TOWER = [(-24.7, 37.2), (-12.2, 42.6), (-6.8, 30.1), (-19.2, 24.6)]        # the tower over the street front
PAVILIONS = [[(39.4, 32.5), (43.9, 22.5), (33.9, 18.0), (29.4, 27.9)],
             [(-52.3, -7.6), (-42.3, -3.2), (-37.9, -13.4), (-47.9, -17.7)],
             [(28.5, 57.2), (33.0, 47.2), (23.0, 42.6), (18.5, 52.7)],
             [(-62.9, 16.9), (-52.8, 21.4), (-48.4, 11.2), (-58.5, 6.8)]]
BLACK_BOX = [(-19.5, -63.8), (-3.6, -56.8), (-6.6, -50.1), (-22.4, -57.1)]  # way 754299891


def draw(h):
    s = h.site(0)       # metres east and north of the pin
    part = h.part

    def en(pts):
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The old building: body, slate roof, the middle range, the tower with a lantern, four corner pavilions.
    p.append(part(en(OLD), 0, 14.0))
    p.append(part(en(OLD), 14.0, 18.0, 4.0, 'hipped'))
    p.append(part(en(MIDDLE), 0, 14.0))
    p.append(part(en(TOWER), 0, 28.0, 14.0, 'pyramidal'))
    tc = (sum(e for e, n in TOWER) / 4, sum(n for e, n in TOWER) / 4)
    lantern = s.circle(tc[1], tc[0], 1.4, 8)
    p.append(part(lantern, 24.0, 32.0, 4.0, 'cone'))
    for q in PAVILIONS:
        p.append(part(en(q), 0, 24.0, 10.0, 'pyramidal'))

    # The 2012 wing, in the frame of the street front: along ENE, out toward the Museumplein.
    f = h.site(66.3)
    # Glass ground floor under the tub, and the tall glass hall between the old building and the tub.
    p.append(part(f.box(-43.4, 41.4, 7.0, 22.4), 0, 5.0))
    p.append(part(f.box(-46.0, 44.0, -2.9, 7.0), 0, 15.0))
    # The tub: full width at the top, its sides drawing in toward the glass below.
    for base, top, inset in ((5.0, 6.5, 4.0), (6.5, 8.5, 2.6), (8.5, 11.0, 1.2), (11.0, 16.0, 0.0)):
        p.append(part(f.box(-47.4 + inset, 45.4 - inset, 7.0 + inset, 26.4 - inset), base, top))
    # The roof plate: one thin slab over tub, hall and square, thickening toward the tub.
    p.append(part(f.box(-49.0, 47.0, -2.9, 32.0), 15.0, 16.0))
    p.append(part(f.box(-51.0, 49.0, -3.0, 38.0), 16.0, 17.0))
    # The black box at the square's end of the tub.
    p.append(part(en(BLACK_BOX), 0, 17.0))

    o = [en(OUTLINE), en(BLACK_BOX)]
    # Its mark: the bathtub under its wide flat roof, on thin glass, with a pavilion spire behind.
    mark = ['.#.........',
            '###........',
            '###########',
            '###########',
            '.#########.',
            '.#########.',
            '..#######..',
            '...#####...',
            '...#...#...',
            '...#...#...']
    # From the Museumplein, looking north-west: the tub and its roof in front, the old building's roofs behind.
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
