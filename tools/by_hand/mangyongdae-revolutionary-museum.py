"""Mangyongdae Revolutionary Museum, Mangyongdae, Pyongyang (opened 1970; architect not published).

Which building: OpenStreetMap way 290551477 carries the museum's name (and Wikidata Q114880211 points to that way);
it is the only large building on the rise north of the Native House, at the head of a paved forecourt with two lawns
that a path climbs to from the road by the pond. Its shape is taken from aerial imagery alone (Esri World Imagery,
zoom 19): a nearly square single-storey pavilion on a paved terrace, under a pale low roof whose four slopes rise to a
raised square in the middle, about half the building's width, with its own four slopes meeting at a point. No
ground-level photograph of the building was found, so the walls carry no detail.

Published: nothing about the building's size. From the map: the footprint, 29.6 m by 28.1 m, which the imagery
confirms. Estimated: every height (eaves about 6 m, read from the short shadow on the north side; the raised middle
and the roof's point from the roof's pattern seen from above), the roof's overhang, the terrace and the steps.
`along` runs with the entrance front from west to east (bearing 79); `out` runs toward the forecourt, south-southeast;
the frame's middle is the building's middle, the front wall at out = 14.
"""


def draw(h):
    s = h.site(79, 38.992900, 125.656775)
    part = h.part
    p = []
    # The terrace the pavilion stands on, wider on the east side, and the steps down to the forecourt.
    p.append(part(s.box(-17.0, 19.5, -16.0, 16.0), 0, 0.6))
    p.append(part(s.box(-5.0, 5.0, 16.0, 18.4), 0, 0.3))
    # The walls, set back under the eaves.
    p.append(part(s.box(-13.6, 13.6, -12.9, 12.9), 0.6, 6.4))
    # The roof: a thin eave slab, then four low slopes over the whole footprint.
    p.append(part(s.box(-14.8, 14.8, -14.05, 14.05), 6.4, 6.9))
    p.append(part(s.box(-14.8, 14.8, -14.05, 14.05), 6.9, 10.1, 3.2, 'pyramidal'))
    # The raised square in the middle, standing out of the slopes, with its own pointed roof.
    p.append(part(s.box(-7.2, 7.2, -6.8, 6.8), 6.9, 9.4))
    p.append(part(s.box(-7.6, 7.6, -7.2, 7.2), 9.4, 11.4, 2.0, 'pyramidal'))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[125.6566384, 38.9927509], [125.6569741, 38.9928023], [125.6569114, 38.9930498], [125.6565757, 38.9929984],
         [125.6566384, 38.9927509]]
    # Its mark: the square hall under its stepped, pointed roof, the door in the middle of the front.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#########.',
            '.####.####.',
            '.####.####.',
            '###########']
    # Seen from the forecourt: the entrance front faces south-southeast, so the camera looks north-northwest.
    return {'o': [o], 'p': p, 'v': 349, 'g': mark}
