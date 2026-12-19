"""Audain Art Museum, 4350 Blackcomb Way, Whistler (Patkau Architects, 2014-2016; opened 12 March 2016).

From Patkau's drawings as published by Dezeen (site plan, ground floor plan, roof plan, sections A and B), Dezeen's
photographs (the bar seen across the meadow with the wing cantilevered on the right; the glazed corridor; the terraced
stair under the bar), Esri aerial imagery, and OpenStreetMap's footprint (way 499207972), which matches the roof plan.
The building is one long gallery bar under a steep metal gable, with a second wing of the same section set off its north
end at about 60 degrees, the whole raised a full storey on a few concrete blocks above the Fitzsimmons Creek floodplain
(published), with a bridge from the drop-off to the entry porch on the west side.
Published: the floor area (5,200 m2) and that the galleries stand a storey above the ground. Taken from the drawings:
the plan (roof plan scaled to the 117 m length of the mapped bar), the 25.5 m width, the pointed ends, the wing's angle
and length, the cores under the bar, the bridge's line. Estimated by scaling section A to that width: the ridge at about
18.7 m, the eaves at about 8.5 m, the underside at about 4.4 m, and the west wall folding in under the eave; the wing is
given the bar's section; the bridge's heights from section B.
`along` runs up the bar from its south end to its north end (bearing 23.5); `out` runs east, toward the meadow and the
wing; the bar's ridge is at out = 0.2 and the pin is on the bar, near its middle.
"""


def draw(h):
    s = h.site(23.5)
    part = h.part
    p = []
    base, eave, ridge = 4.4, 8.5, 18.7
    # The cores that carry the bar, at the ground (ground floor plan): the service block and loading bay at the north
    # end, two blade piers, the stair and storage block in the middle, the lobby core at the south end.
    for ring in ([(52.1, 6.7), (41.3, 12.5), (37.0, 12.5), (37.8, -3.5), (39.4, -5.0), (52.5, -5.0)],
                 [(20.0, 3.9), (17.4, 0.0), (18.7, -4.9), (21.1, -0.9)],
                 [(0.0, 3.9), (1.3, 0.0), (-0.3, -4.9), (-1.6, -0.9)],
                 [(-20.7, 8.3), (-30.9, 8.0), (-34.5, -4.3), (-26.1, -5.4), (-21.0, -3.5)],
                 [(-47.7, 3.3), (-54.1, 3.9), (-56.3, -0.3), (-52.8, -5.2), (-48.0, -5.2)]):
        p.append(part(s.ring(ring), 0, base))
    # The bar: the gallery body, the glazed corridor flush with the east eave, the west wall folding in under the eave.
    p.append(part(s.box(-63.8, 54.0, -9.4, 12.75), base, eave))
    p.append(part(s.box(-63.8, 54.0, -11.6, -9.4), 6.6, eave))
    p.append(part(s.box(-63.8, 54.0, -12.75, 12.75), eave, ridge, ridge - eave, 'gabled'))
    # Its pointed ends.
    for tip, corner in ((57.7, 54.0), (-67.4, -63.8)):
        p.append(part(s.ring([(corner, 12.75), (tip, 0.2), (corner, -9.4)]), base, eave))
        p.append(part(s.ring([(corner, 12.75), (tip, 0.2), (corner, -12.75)]), eave, ridge, ridge - eave, 'pyramidal'))
    # The wing, set off the bar's ridge at its north end and running east-north-east past it; same section, its own
    # pointed end, cantilevered over the meadow's edge.
    w = h.site(83.9, *reversed(s.at(31.9, 0.2)))
    p.append(part(w.box(0, 46.0, -11.3, 11.3), base, eave))
    p.append(part(w.box(0, 46.0, -12.75, 12.75), eave, ridge, ridge - eave, 'gabled'))
    p.append(part(w.ring([(46.0, 11.3), (50.0, 0), (46.0, -11.3)]), base, eave))
    p.append(part(w.ring([(46.0, 12.75), (50.0, 0), (46.0, -12.75)]), eave, ridge, ridge - eave, 'pyramidal'))
    # The wing's stair core at the ground.
    p.append(part(w.box(30.0, 36.0, -5.4, 0.6), 0, base))
    # The bridge from the drop-off, rising west to east into the entry porch.
    b = h.site(265.3, *reversed(s.at(-30.8, -13.05)))
    for a0, a1, lo, hi in ((0, 9, 4.0, 5.6), (9, 18, 3.0, 4.6), (18, 26, 2.0, 3.6)):
        p.append(part(b.box(a0, a1, -1.4, 1.4), lo, hi))
    # The ground the building covers: the roof plan's outline.
    wing_pts = [w.at(46.0, 12.75), w.at(50.0, 0), w.at(46.0, -12.75)]
    o = [s.at(-67.4, 0.2), s.at(-63.8, 13.05), s.at(24.9, 13.05)] + wing_pts[::-1] + \
        [s.at(54.0, 12.5), s.at(57.7, 0.2), s.at(54.0, -13.05), s.at(-55.3, -13.05), s.at(-62.9, -10.9)]
    # Its mark: the bar seen across the meadow, the long steep roof over the glazed band, on its blocks.
    mark = ['...........',
            '..#######..',
            '.#########.',
            '###########',
            '...........',
            '###########',
            '.#..#...#..',
            '.#..#...#..']
    # Seen from the meadow, as in the photographs: the camera looks west-north-west at the bar's long east side.
    return {'o': [o + [o[0]]], 'p': p, 'v': 293, 'g': mark}
