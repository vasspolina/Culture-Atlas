"""e-flux, New York: the company's building at 172 Classon Avenue, Clinton Hill, Brooklyn.

e-flux is an organisation (publisher, announcement service, platform) rather than a museum, so the building drawn is
the one it occupies and that holds its public room: 172 Classon Avenue, home since about 2018 of the e-flux offices and
of the e-flux Screening Room, a cinema of about one hundred seats (e-flux announcement 432561; its event pages mention a
freight elevator up into the office). NYC PLUTO lists the lot (block 1895, lot 55) as a two-storey light-industrial
building (class F5) built in 1931, owner "172 Classon Corporation", 27,653 sq ft of floor area. That is twice the
mapped footprint below (about 1,255 m2), which ties the lot's floor area to this building and not to its neighbours.

Where it stands: OpenStreetMap way 250351034 (addr 172 Classon Avenue, NYC building id 3342386, height 9.0 from the
city's footprint survey), on the west side of Classon Avenue between Myrtle Avenue and Park Avenue. The record's pin
sits on it.

Sources: the OpenStreetMap outline (used as it is), PLUTO (storeys, year, floor area), and the Esri World Imagery
aerial at zoom 20, which shows the roof in four pieces: a front range along Classon Avenue with a stair or elevator
bulkhead, a large clean flat roof in the middle, a narrow strip along the north party wall, and an older rear range
at the west with a long ridged skylight. No street photograph of the building was found (Wikimedia Commons has none
within 100 m; the New York Review of Architecture piece on it is paywalled), so the front is drawn plain.
Published: two storeys, 1931, the footprint, the city's 9.0 m roof height. Estimated: the middle block is taken as
the tallest at 9.0 m and the other ranges a little lower (8.0 to 8.5 m); bulkhead 2.5 m above the roof; the skylight
ridge 1 m. The aerial is offset by 2 to 3 m from the map, so the roof divisions are placed from it to about 1.5 m.

Frame: origin at the mapped north-east corner on Classon Avenue; `along` runs south along the Classon Avenue front
(bearing 170.2), `out` runs west into the block.
"""


def draw(h):
    s = h.site(170.2, 40.6948051, -73.9613818)
    P = h.part
    o = s.ring([(0, 0), (30.2, 0.2), (30.0, 32.8), (22.1, 32.8), (22.1, 45.0), (-0.3, 44.9), (-0.2, 38.9)])
    parts = [
        # front range along Classon Avenue (two storeys)
        P(s.ring([(0, 0), (30.2, 0.2), (30.1, 12), (0, 12)]), 0, 8.5),
        # middle block: the large flat roof, the tallest piece
        P(s.box(6, 30.1, 12, 32.8), 0, 9.0),
        # narrow strip along the north party wall
        P(s.box(0, 6, 12, 32.8), 0, 8.5),
        # rear range at the west, older roof
        P(s.ring([(0, 32.8), (22.1, 32.8), (22.1, 45.0), (-0.3, 44.9), (-0.2, 38.9)]), 0, 8.0),
        # long ridged skylight on the rear range
        P(s.box(1.5, 4.5, 33.5, 43.5), 8.0, 9.0, 1.0, 'gabled'),
        # stair / elevator bulkhead on the front range
        P(s.box(13.3, 17.1, 3.5, 7.1), 8.5, 11.0),
    ]
    g = ['...........',
         '.........#.',
         '###########',
         '#.##.##.###',
         '###########',
         '#.##.##.###',
         '###########',
         '#.##.##..##',
         '#######..##']
    return {'o': [o], 'p': parts, 'v': 260, 'g': g}
