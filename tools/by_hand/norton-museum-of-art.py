"""Norton Museum of Art, 1450 South Dixie Highway, West Palm Beach (Marion Sims Wyeth, 1941; Nessel Wing 2001;
West Wing and entrance canopy by Foster + Partners with CBT Architects, opened February 2019).

From two photographs of the Dixie Highway front (Wikimedia Commons, "Norton Museum of Art Front Facade.jpg" and
"Norton Museum of Art front at dusk.jpg"), Esri World Imagery seen from above, OpenStreetMap's footprint (way 473237757,
which matches the imagery, banyan notch included) and Architectural Record and Wikipedia. Published: the canopy is
43 ft (13.1 m) high and reaches about 45 ft (13.7 m) over the entrance, with a curved cut for an old banyan tree; the
entrance faces South Dixie Highway, on the axis of the 1941 courtyard building. Estimated: the tall south block with
the lettering at 16 m (scaled from the frontal photograph against the canopy), the West Wing roof level with the canopy,
and every height of the older building east of it (walls about 8 m, hipped tiled roofs 2.5 to 4 m, the plant tower
10 m), which comes only from its roofs in the imagery. `along` runs north, `out` runs east; both are metres from the
record's pin, which falls in the 1941 courtyard. The banyan stands in the notch at out = -71, along = 17.
"""


def draw(h):
    s = h.site(0, 26.70065, -80.05312)
    part = h.part

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    def ring(pts):            # (east, north) pairs
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The West Wing, Foster's block on South Dixie Highway: its walls stand back under the canopy at out = -53.
    p.append(part(box(-53, -28, -30, 41), 0, 13.1))
    p.append(part(box(-43, -39, 1, 5), 13.1, 14.0))              # the Great Hall's oculus
    # The canopy: a thin slab out to the street, cut in a curve round the banyan on its north side, its soffit
    # sloping down to the walls behind.
    notch = [(-65.5, 32.1), (-64.0, 33.3), (-62.5, 34.1), (-60.9, 34.2), (-59.6, 34.0), (-57.7, 33.0), (-55.8, 30.5),
             (-54.8, 27.8), (-54.1, 22.3), (-54.2, 15.4), (-54.5, 10.2), (-55.4, 6.5), (-56.8, 3.4), (-58.6, 1.5),
             (-60.5, 0.7), (-62.6, 0.6), (-64.3, 1.3), (-65.8, 2.4)]
    p.append(part(ring([(-53, 41.0), (-65.3, 41.3)] + notch + [(-66.4, -30), (-53, -30)]), 11.6, 13.1))
    p.append(part(box(-58, -53, -30, 0.5), 9.6, 11.6))
    # Under the canopy, south of the glass front of the Great Hall: the white wall with the museum's name.
    p.append(part(box(-57, -53, -30, -9), 0, 9.6))
    # The tall south block that carries the lettering, with a pyramid skylight.
    p.append(part(box(-66.9, -25.3, -55.5, -30), 0, 16.0))
    p.append(part(box(-61, -50, -51, -44), 16.0, 17.6, 1.6, 'pyramidal'))
    # The plant tower north of the West Wing, with its chillers' deck.
    p.append(part(box(-26.7, -16.4, 40.5, 59), 0, 10.0))
    p.append(part(box(-31.5, -16.2, 54.7, 61.3), 0, 9.0))
    # The 1941 building and its later wings round the courtyard (out -8.6 to 18.5, along -7 to 11, left open).
    p.append(part(box(-28, -8.6, -19, 40.5), 0, 8.0))            # west range
    p.append(part(box(-8.6, 18.5, 11, 28.4), 0, 8.0))            # north range
    p.append(part(box(-8.6, 18.5, -19, -7), 0, 8.0))             # south of the court
    p.append(part(box(18.5, 46, 20, 28), 0, 9.0))                # north-east corner
    p.append(part(box(18.5, 47.8, 11, 20), 0, 11.0, 3.0, 'hipped'))
    p.append(part(box(18.5, 27, -10.4, 11), 0, 10.5, 2.5, 'hipped'))
    p.append(part(box(27, 35, -10.4, 11), 0, 7.0))
    p.append(part(box(17.6, 47, -18.9, -10.2), 0, 11.0, 3.0, 'hipped'))
    p.append(part(box(-6.1, 6.1, 28.4, 42.1), 0, 11.0, 3.0, 'hipped'))   # the north pavilion
    p.append(part(box(-28, -16, 18, 27), 8.0, 11.0, 3.0, 'hipped'))
    p.append(part(box(-6.4, 16.7, 14.3, 26.8), 8.0, 12.0, 4.0, 'hipped'))
    # The south range: two hipped pavilions and a long gabled gallery between them.
    p.append(part(box(-28, 37, -31.7, -19), 0, 8.0))
    p.append(part(box(-28, -11, -30, -20), 8.0, 11.0, 3.0, 'hipped'))
    p.append(part(box(-13, 20, -29, -21), 8.0, 10.5, 2.5, 'gabled'))
    p.append(part(box(19.5, 35.5, -30, -20), 8.0, 11.0, 3.0, 'hipped'))
    # The glass-walled extension and covered walk along the south side, onto the sculpture garden.
    p.append(part(box(-25.2, 18.9, -41, -31.7), 0, 5.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    outline = [(-31.4, 61.4), (-31.5, 54.8), (-26.6, 54.6), (-26.9, 40.4), (-65.3, 41.3)] + notch + [
        (-66.9, -55.0), (-25.3, -55.8), (-25.0, -40.5), (18.8, -41.3), (19.0, -31.5), (36.9, -31.9), (37.2, -18.7),
        (46.9, -18.9), (47.0, -10.5), (34.9, -10.2), (35.3, 11.2), (47.7, 11.0), (47.9, 20.1), (45.9, 20.2),
        (46.0, 27.8), (5.9, 28.6), (6.2, 42.0), (-6.1, 42.2), (-6.2, 40.4), (-16.6, 40.6), (-16.2, 59.2), (-18.0, 61.1)]
    # Its mark: the Dixie Highway front, the canopy slab cantilevered over the walls, the tall lettered block at right.
    mark = ['........###',
            '###########',
            '###########',
            '..#.##..###',
            '..#.##..###',
            '..#.##..###',
            '###########']
    # Seen from South Dixie Highway, a little from the south-west as in the photographs: the camera looks east-north-east.
    return {'o': [ring(outline)], 'p': p, 'v': 75, 'g': mark}
