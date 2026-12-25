"""Art Gallery of Ontario, 317 Dundas Street West, Toronto (Darling and Pearson 1918 to 1935, John C. Parkin 1974 to 1977,
Barton Myers and KPMB 1993; Transformation AGO, Frank Gehry, 2004 to 2008).

Measured: every position and height here is read from the City of Toronto's 3D massing model (open data, "3D Massing",
multipatch edition of 2025), which holds the gallery in detail. It fits OpenStreetMap's outline (way 141693334)
within about a metre, except along Dundas, where the Galleria's lip lies up to 2 m further in; the outline follows
the city's line there and OpenStreetMap's elsewhere.
- The titanium south block: roof at 38.4 m, underside at 12 m, three rooftop boxes to 42.5 m (the published "about
  140 ft" is the top of those boxes, not the roof).
- The Galleria Italia, a glass visor curved in plan that leans back as it rises, from 3 m to about 20 m; at both ends its
  skin runs on past the building as a free-standing sail. Drawn in stacked slices, each with the front line measured
  at that height.
- The galleries behind at 17.3 to 17.5 m with their skylights, the lower wings at 11.3 m, the sawtooth skylights at the
  west end, Walker Court's glass gable between two smaller ones, the wing on Beverley Street at 8.6 m.
- The two spiral stairs that break out of the south block, one over Walker Court and one on the south face above The
  Grange, and the two outdoor spiral stairs at its foot.
- The Grange (1817): eaves 8 m, hipped roof to 9.9 m, a pediment to the park; its west wing 8.7 m.
Photographs (Wikimedia Commons: aerial from the south, Grange Park, Dundas Street, the roofs from the stair) agree part by
part. Simplified: the spirals are rings of flat steps, the sails are 1.2 m thick, the columns under the visor and small
roof plant are left out.
Left out on purpose: the Dani Reiss gallery over the loading dock east of the south block. It was still being clad in
August 2026 (photograph from McCaul Street) and opens on 25 September 2027 (The Art Newspaper, November 2026); add it
when it is finished.
Satellite imagery (Esri) confirms the position; the pin falls on Walker Court.
`along` runs east-north-east along Dundas Street (bearing 74); `out` runs south-south-east from Dundas to Grange Park.
"""

# The visor. Stations along Dundas; the lip's front edge; the back (top) edge of the two sails.
WEST = [-62.5, -60, -57, -54, -51]
MAIN = [-50, -40, -30, -20, 0, 20, 40, 60, 70, 77.5]
EAST = [79, 82, 86, 90, 95, 100, 104, 108]
LIP = [(-62.5, -32.3), (-57, -33.5), (-50, -33.9), (-40, -34.6), (-20, -35.8), (0, -36.5), (20, -37.1), (40, -37.3), (60, -37.5),
       (70, -37.3), (80, -37.1), (90, -36.7), (100, -36.0), (108, -35.3), (111, -34.7)]
SAIL_W = [-27.0, -28.2, -29.5, -30.6, -31.7]
SAIL_E = [-34.0, -32.5, -30.5, -29.5, -28.0, -26.2, -24.2, -22.0]
# base, top, front of the west sail, front of the main visor, its back, front of the east sail (None: the sail is lower)
SLICES = [
    (6.2, 7.7, [-29.0, -29.8, -30.6, -31.6, -32.7], [-32.0, -33.2, -34.0, -34.6, -35.5, -35.8, -36.0, -35.8, -35.5, -35.2],
     [-23, -23, -29, -29, -29, -29, -29, -27, -26, -26], [-35.2, -35.0, -34.8, -34.2, -33.8, -33.0, -32.0, -31.0]),
    (7.7, 9.5, [-28.5, -29.3, -30.3, -31.5, -32.7], [-31.8, -33.2, -34.0, -34.5, -35.5, -35.8, -36.0, -35.7, -35.2, -34.8],
     [-23, -23, -29, -29, -29, -29, -29, -27, -26, -26], [-34.8, -34.5, -34.0, -33.8, -33.0, -32.2, -31.2, -30.0]),
    (9.5, 11.5, [-27.8, -28.8, -30.0, -31.5, -32.7], [-31.2, -32.8, -33.8, -34.5, -35.2, -35.7, -35.8, -35.2, -34.8, -34.0],
     [-23, -23.5, -29, -29, -29, -29, -29, -27, -27, -26.5], [-34.6, -33.8, -33.2, -32.8, -32.2, -31.2, -30.2, -28.5]),
    (11.5, 13.5, [None, -28.6, -30.0, -31.5, -32.7], [-30.8, -32.5, -33.5, -34.2, -35.0, -35.5, -35.5, -34.8, -33.8, -33.0],
     [-23.8, -24.5, -29, -29, -29, -29, -29, -27.5, -27.5, -27], [-34.5, -33.3, -32.8, -32.0, -31.5, -30.2, -29.0, -27.0]),
    (13.5, 15.5, [None, None, -30.0, -31.5, -32.7], [-30.0, -31.8, -32.8, -33.5, -34.5, -34.8, -35.0, -34.0, -33.0, -31.8],
     [-25, -25.5, -29, -29, -29, -29, -29, -28.5, -28, -27.5], [None, -33.0, -32.0, -31.5, -30.5, -29.2, -27.8, -25.2]),
    (15.5, 17.3, [None, None, -30.0, -31.5, -32.7], [-29.0, -30.8, -31.8, -32.5, -33.5, -33.8, -33.8, -32.8, -31.8, -30.5],
     [-26, -26.8, -29, -29, -29, -29, -29, -29, -28.8, -28.2], [None, None, -31.5, -30.8, -29.8, -28.0, -26.0, -23.2]),
    (17.3, 18.7, [None, None, -30.0, -31.5, -32.7], [-28.2, -30.0, -31.0, -31.5, -32.5, -33.0, -33.0, -31.8, -30.5, -29.5],
     [-27, -27.5, -28, -28.7, -28.8, -29, -29.2, -29.5, -29, -28.5], [None, None, -31.0, -30.2, -29.0, -27.0, -24.8, None]),
    (18.7, 20.3, None, [-27.6, -29.0, -29.8, -30.5, -31.2, -31.5, -31.8, -30.8, -29.6, None],
     [-27.2, -28, -28.5, -29, -29.5, -29.8, -30, -30, -29.2, None], None),
]
OUTLINE = [(-1.7, 52.8), (-19.5, 52.8), (-19.5, 59.9), (-29.0, 59.9), (-29.1, 58.1), (-59.2, 58.2), (-59.3, 32.8), (-54.9, 32.8),
           (-54.9, 30.9), (-52.8, 30.8), (-52.8, 26.6), (-54.9, 26.5), (-55.0, 6.5), (-51.5, 6.5), (-51.5, 2.1), (-59.2, 2.1),
           (-59.3, -27.4)] + LIP + [(108.5, -22.5), (104.0, -24.5), (104.0, -20.0), (100.0, -20.0), (100.0, -10.6),
           (112.5, -10.6), (112.5, -4.7), (86.3, -4.7), (86.3, -0.5), (57.9, 0.2), (57.9, 1.4), (59.4, 1.4), (59.4, 52.7),
           (37.8, 52.7), (23.7, 53.7), (23.7, 67.7), (4.1, 67.8), (4.0, 65.0), (-3.0, 65.0), (-3.2, 59.9), (-12.3, 59.9),
           (-12.3, 52.7)]


def draw(h):
    s = h.site(74, 43.65361, -79.39278)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    def falls(a0, a1, o0, o1, base, top, roof, bearing):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, 'skillion')
        q[5] = bearing
        p.append(q)

    def sail(stations, front, back, base, top):
        pts = [(a, f, min(f + 1.2, b)) for a, f, b in zip(stations, front, back) if f is not None]
        if len(pts) > 1:
            p.append(part(s.ring([(a, f) for a, f, _ in pts] + [(a, max(b, f + 0.3)) for a, f, b in reversed(pts)]), base, top))

    # Dundas Street: the ground floor set back, the canopy, then the visor and its sails, slice by slice.
    box(-50, 78, -30, -25, 0, 3.0)
    p.append(part(s.ring(LIP[2:10] + [(77.5, -37.2), (77.5, -26), (-33, -29), (-33, -25), (-50, -25)]), 3.0, 6.2))
    p.append(part(s.ring(LIP[:3] + [(-50, -31.9), (-57, -31.5), (-62.5, -30.3)]), 5.0, 6.2))
    p.append(part(s.ring([(77.5, -37.2)] + LIP[10:] + [(108, -32), (100, -33.5), (90, -34.6), (77.5, -35.4)]), 5.0, 6.2))
    for base, top, west, front, back, east in SLICES:
        run = [(a, f, b) for a, f, b in zip(MAIN, front, back) if f is not None]
        p.append(part(s.ring([(a, f) for a, f, _ in run] + [(a, b) for a, _, b in reversed(run)]), base, top))
        if west:
            sail(WEST, west, SAIL_W, base, top)
        if east:
            sail(EAST, east, SAIL_E, base, top)

    # The galleries behind the visor, their skylights and plant rooms.
    p.append(part(s.ring([(-33, -29), (46, -29), (46, -9.7), (44.5, -9.7), (44.5, 0), (19.5, 0), (19.5, -1.8), (-6.5, -1.8), (-6.5, 0.5),
                          (-33, 0.5)]), 0, 17.5))
    for a0, a1 in ((-23.5, -17), (-15, -8.5), (2.2, 15.5), (24.5, 31), (33, 39.7)):
        box(a0, a1, -28.6, -23, 17.5, 20.0)
    box(-25, -10.3, -11, -5, 17.5, 21.8)
    box(23.3, 38, -11.7, -5.7, 17.5, 21.6)
    box(46, 66, -28, -14, 0, 13.4)
    box(46, 66, -14, -9.7, 0, 11.3)
    box(44.5, 66.3, -9.7, 0.2, 0, 17.3)
    # The lower wings at both ends; the sawtooth skylights at the west one.
    p.append(part(s.ring([(66, -28.5), (99.5, -28.5), (99.5, -24), (104, -24), (104, -20), (100, -20), (100, -10.6), (112.5, -10.6),
                          (112.5, -4.7), (86.3, -4.7), (86.3, -0.5), (66, -0.5)]), 0, 11.3))
    p.append(part(s.ring([(-59.2, -25.5), (-33, -25.5), (-33, 1.3), (-46, 1.3), (-46, 33), (-52.8, 33), (-52.8, 28), (-54.8, 28), (-54.8, 8.7),
                          (-51.6, 8.7), (-51.6, 2.7), (-59.2, 2.7)]), 0, 11.2))
    for o in (-21.2, -18.2, -15.2, -12.2, -9.2, -5.7, -2.7):
        falls(-57, -41.7, o, o + 2.1, 11.2, 13.1, 1.9, 164)

    # Around Walker Court.
    p.append(part(s.ring([(-46, 1.3), (-31.7, 1.3), (-31.7, 8.3), (-17.3, 8.3), (-17.3, 27.3), (-22.9, 27.3), (-22.9, 52.6), (-54.6, 52.6),
                          (-54.6, 33), (-46, 33)]), 0, 17.3))
    box(-31.7, -17.3, 0.5, 8.3, 0, 15.8)
    box(34.2, 44.5, 0, 7.2, 0, 15.8)
    p.append(part(s.ring([(44.5, 0.2), (58.3, 0.2), (58.3, 7), (54.7, 7), (54.7, 26.3), (58.7, 26.3), (58.7, 40), (55, 40), (55, 51.3), (37.7, 51.3),
                          (37.7, 26.7), (32.5, 26.7), (32.5, 7.2), (44.5, 7.2)]), 0, 17.3))
    box(54.7, 58.7, 7, 26.3, 0, 11.1)
    box(55, 59.1, 40, 51.3, 0, 11.1)
    box(-7.2, 20.7, -1.8, 1.4, 0, 11.3)
    box(30.5, 34.2, 0, 7.2, 0, 11.3)
    box(30.5, 32.5, 7.2, 26.7, 0, 11.3)
    falls(-7.2, 6.8, 1.4, 27.2, 0, 17.4, 5.5, 254)
    falls(6.8, 20.7, 1.4, 27.2, 0, 17.4, 5.5, 74)
    p.append(part(s.box(-17.3, -7.2, 0.5, 27.3), 0, 12.3, 2.6, 'gabled'))
    p.append(part(s.box(20.7, 30.5, 0, 26.9), 0, 12.3, 2.6, 'gabled'))

    # The titanium south block over its base, and the three boxes on its roof.
    box(-22.9, 37.7, 27.2, 51.8, 0, 12.0)
    box(-22.9, 37.7, 27.2, 52.9, 12.0, 38.4)
    box(-17.5, -9, 32.5, 39.7, 38.4, 42.5)
    box(3.7, 10.7, 32.2, 43.2, 38.4, 42.5)
    box(23.2, 31.7, 32, 39, 38.4, 42.5)
    # The stair over Walker Court.
    p.append(part(s.ring([(3.0, 24.6), (3.2, 22.9), (3.8, 21.4), (5.5, 20.4), (7.2, 20.6), (8.5, 21.1), (12.8, 24.8), (12.3, 27.2),
                          (4.3, 27.2)]), 17.4, 29.0))
    p.append(part(s.ring([(4.3, 25), (8.0, 23), (9.5, 22.6), (12.8, 24.8), (12.3, 27.2), (4.3, 27.2)]), 29.0, 31.3))
    p.append(part(s.ring([(9.4, 22), (10.2, 21.3), (13.0, 21.5), (14.2, 23.5), (13.3, 25.3), (12.3, 27.2), (8.8, 27.2)]), 16.0, 20.4))
    # The stair on the south face: out at the top, round over The Grange, back in one floor below.
    p.append(part(s.ring([(-4.4, 52.9), (-0.9, 52.9), (0.6, 55.2), (0.2, 57.5), (-4.4, 57.3)]), 26.5, 31.0))
    for d0, d1, base, top in ((-50, 10, 25.5, 29.5), (10, 80, 24.5, 28.3), (80, 150, 23.5, 27.3), (150, 205, 22.0, 26.3)):
        p.append(part(s.arc(0.6, 58.8, 2.3, 4.4, d0, d1, 6), base, top))
    box(-0.9, 4.5, 52.9, 56.2, 19.0, 23.5)
    # The two outdoor stairs at the foot of the block.
    p.append(part(s.arc(-16.7, 57.8, 1.6, 3.7, 0, 180, 10), 5.0, 9.5))
    p.append(part(s.arc(-16.7, 57.8, 1.6, 3.7, 180, 360, 10), 7.5, 12.0))
    p.append(part(s.arc(27.6, 56.6, 1.4, 3.3, 0, 180, 10), 6.5, 11.0))
    p.append(part(s.arc(27.6, 56.6, 1.4, 3.3, 180, 360, 10), 7.5, 12.0))

    # The wing on Beverley Street and the curved-roofed pavilion at its end.
    p.append(part(s.ring([(-59.8, 34.3), (-54.6, 34.3), (-54.6, 52.6), (-28.5, 52.6), (-28.5, 60.3), (-59.4, 60.6)]), 0, 8.6))
    box(-28.5, -22.9, 52.6, 59.8, 0, 10.3)
    # The Grange: the main house, its pediment to the park, and the lower west wing.
    p.append(part(s.box(4.0, 23.7, 54.0, 67.7), 0, 9.9, 1.9, 'hipped'))
    falls(8.9, 13.9, 61, 67.8, 8.0, 10.2, 2.1, 254)
    falls(13.9, 18.9, 61, 67.8, 8.0, 10.2, 2.1, 74)
    p.append(part(s.ring([(4.0, 53.3), (4.0, 61.8), (-3.0, 61.8), (-3.2, 59.9), (-12.0, 59.9), (-12.0, 53.3)]), 0, 8.7))

    # Its mark: the Galleria's ribbed glass along Dundas and the titanium block rising behind it.
    mark = ['....#####..',
            '....#####..',
            '....#####..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#.......#.']
    # Seen from Dundas Street, looking south-south-east at the Galleria Italia.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 164, 'g': mark}
