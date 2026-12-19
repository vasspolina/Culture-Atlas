"""Qasr Al Hosn, Abu Dhabi: the inner fort (watchtower 1761, fort 1793) inside the outer palace (1939-45), coral and sea
stone rendered white; conserved 2007-18 and reopened in 2018.

Sources: OpenStreetMap's multipolygon "Qasr Al Hosn" (relation 2307153: the outer palace's ring round a courtyard, and the
inner fort's ring round its own court in the courtyard's north-west corner), which the Esri aerial confirms within a few
metres; photographs on Wikimedia Commons ("Qasr al Hosn in 2019.jpg", "Qasr al-Hosn (1)-(3).jpg", "Qasr Al Hosn in Front
of skyline.jpg", "QasrAlHosn.jpg"): the long east front on the plaza with the round lantern tower at its north end and a
square tower at its south end, a second square tower in the south front, the plain north curtain wall, the two-storey
arcade on the courtyard side of the east wing, and the squat round tower at the inner fort's north-east corner (the
original burj, by the conservation reports). Published: the plan (OpenStreetMap, about 90 by 80 m) and a 30 m main
watchtower (Wikipedia). Estimated from the photographs, scaled to the walls: wings and curtain walls 9-9.5 m, the
lantern tower 22 m to its crenellations and 27 m to the lantern's dome, the square towers 15-16 m, the burj 13.5 m, the
inner fort's ranges 7-12 m. The small courtyard pavilions and the west-wing tower come from the aerial only.
The Cultural Foundation, south-east across the plaza, is left out.

`along` runs east-north-east along the south front (bearing 79.8), from the pin, which stands in the east wing; `out`
runs square to it, south-south-east, so the north wall is at out -36 to -43 and the south front at out 44.2. The outer
palace runs from along -85 (west) to 5.4 (east).
"""


def draw(h):
    s = h.site(79.8, 24.48234, 54.35528)
    part = h.part
    p = []

    def north(a):
        """The outer face of the north wall, which runs about 5 degrees off the south front, as mapped."""
        return -43.3 + (a + 85.5) * 7.7 / 90.6

    def strip(a0, a1, o0_extra, o1_extra):
        """A band along the north wall, from o0_extra to o1_extra metres in from its outer face."""
        return s.ring([(a0, north(a0) + o0_extra), (a1, north(a1) + o0_extra), (a1, north(a1) + o1_extra), (a0, north(a0) + o1_extra)])

    # The outer palace: four ranges round the big courtyard.
    p.append(part(s.ring([(-6.0, north(-6.0) + 3.5), (5.4, north(5.4)), (5.4, 44.2), (-6.0, 44.2)]), 0, 9.5))   # east wing, on the plaza
    p.append(part(s.box(-84.9, 5.4, 34.7, 44.2), 0, 9.5))                         # south wing
    p.append(part(s.box(-84.9, -80.5, north(-84.9), 11.8), 0, 9.0))               # west wing, its narrow north half
    p.append(part(s.box(-84.9, -76.6, 11.8, 34.7), 0, 9.0))                       # and its deeper south half
    p.append(part(strip(-84.9, -6.0, 0, 3.6), 0, 9.0))                            # the plain north curtain wall
    p.append(part(s.box(-6.3, 1.3, -32.5, -26.3), 0, 9.5))                        # the stair block behind the lantern tower
    # The lantern tower at the north-east corner: a tapering drum, a corbelled crenellated top, a lantern and its dome.
    ta, to = 0.6, -34.0
    p.append(part(s.circle(ta, to, 5.0), 0, 10.0))
    p.append(part(s.circle(ta, to, 4.6), 10.0, 19.5))
    p.append(part(s.circle(ta, to, 5.1), 19.5, 22.0))
    p.append(part(s.circle(ta, to, 2.0, 24), 22.0, 24.5))
    p.append(part(s.circle(ta, to, 2.2, 24), 24.5, 27.0, 2.2, 'dome'))
    # The square towers: at the south-east corner of the east front, in the south front, and in the west wing.
    p.append(part(s.box(-4.0, 5.4, 34.0, 44.2), 0, 16.0))
    p.append(part(s.box(-38.0, -27.0, 32.5, 44.2), 0, 15.0))
    p.append(part(s.box(-84.9, -76.6, 6.0, 15.0), 0, 12.0))
    # Rooms standing in the courtyard: one against the east wing's arcade, one free-standing to the north.
    p.append(part(s.box(-10.5, -6.0, -5.5, 3.5), 0, 7.0))
    p.append(part(s.box(-15.0, -7.0, -24.0, -16.5), 0, 5.0))
    # The inner fort in the courtyard's north-west corner: four ranges round its court.
    p.append(part(s.box(-74.0, -36.0, -36.0, -30.0), 0, 8.0))                     # north range
    p.append(part(s.box(-39.0, -33.0, -31.0, 2.4), 0, 9.0))                       # east range, the tall white block
    p.append(part(s.box(-76.5, -33.0, -7.0, 2.4), 0, 7.0))                        # south range
    p.append(part(s.box(-77.0, -68.0, -36.5, -7.0), 0, 7.0))                      # west range
    p.append(part(s.box(-49.0, -42.0, -35.5, -26.0), 0, 12.0))                    # the two-storey block with arched windows
    p.append(part(s.box(-69.0, -64.5, -30.0, -19.0), 0, 11.0))                    # a second tall block, on the west side
    # The burj at the inner fort's north-east corner: squat, tapering, crenellated.
    ba, bo = -35.5, -32.0
    p.append(part(s.circle(ba, bo, 4.3), 0, 6.0))
    p.append(part(s.circle(ba, bo, 3.9), 6.0, 11.5))
    p.append(part(s.circle(ba, bo, 4.2), 11.5, 13.5))
    # The ground the palace covers: OpenStreetMap's outer ring.
    o = s.ring([(-84.3, 44.2), (5.6, 44.2), (5.1, -35.6), (-85.5, -43.3)])
    # Its mark: the east front from the plaza, the square tower at its south end and the lantern tower at its north end.
    mark = ['.........#.',
            '........###',
            '........###',
            '##......###',
            '##......###',
            '###########',
            '###########',
            '###########']
    # Seen from the plaza to the east-north-east, as in the photographs: the camera looks west-south-west at the east front.
    return {'o': [o], 'p': p, 'v': 250, 'g': mark}
