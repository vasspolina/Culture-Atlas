"""Speed Art Museum, 2035 South Third Street, Louisville (Arthur Loomis, 1927; additions 1954, 1983 and 1990s;
North Building by wHY, Kulapat Yantrasast, 2016).

Sources: OpenStreetMap's footprint of the whole complex (way 334900781, "J B Speed Art Museum"), which matches Esri
satellite imagery; Wikimedia Commons photographs ("Speed Art Museum historic entrance.jpg", "Speed Art Museum 2.jpg",
"Speed Art Museum 3.jpg", "Speed Art Museum.jpg", "Louisville Speed Museum.jpg"); Wikipedia and Architectural Record
(North Building three storeys, about 62,500 sq ft; fritted-glass ground floor, two cantilevered galleries in corrugated
aluminium, board-formed concrete cores; plaza open to Third Street and the campus).

The 1927 building is the long limestone range facing Third Street: one tall storey with a raised central block round
a portico of two columns in antis, and a long gabled skylight along its roof (seen in the imagery, 61 m long,
symmetrical about the portico, which OpenStreetMap maps as a 1 m bump). Behind it the later additions fill the block at
about one gallery height. The North Building stands to the north across a short link: a glass ground floor, a second
storey band, and a top gallery box that cantilevers some 6 m north over the plaza (the roof in the imagery runs past
the mapped footprint). No heights are published: the wings (10.5 m), central block (13 m), additions (9 m) and the
North Building's storeys (5.5 / 11.5 / 19.5 m) are estimated from the photographs.

`along` runs with Third Street, north-north-east (bearing 8); `out` runs away from the street, east; the 1927 facade
is at out = -38, the North Building's glass west face at out = -53.6.
"""


def draw(h):
    s = h.site(8)
    part = h.part
    p = []
    # The 1927 building: two wings, the raised central block and its portico, the gabled skylight along the roof.
    p.append(part(s.box(-50.5, -30, -38, -18), 0, 10.5))
    p.append(part(s.box(-10.5, 10.5, -38, -18), 0, 10.5))
    p.append(part(s.box(-30, -10.5, -38, -18), 0, 12.0))
    p.append(part(s.box(-28, -12.5, -39, -33), 0, 13.0))
    p.append(part(s.box(-46, 6, -33, -23), 10.5, 13.0, 2.5, 'gabled'))
    # The link to the north, low.
    p.append(part(s.box(10.5, 22.4, -38, -18), 0, 8.0))
    # The later additions behind, at one gallery height, as OpenStreetMap outlines them.
    p.append(part(s.ring([(-50.5, -18), (22.4, -18), (22.6, -9.9), (22.6, 17.7), (16.6, 17.7), (16.6, 24.3), (10.7, 24.3),
                          (10.7, 37.8), (-8.1, 37.8), (-8.1, 29.9), (-25.9, 29.9), (-25.8, 21.2), (-35.7, 21.2),
                          (-35.7, 12.1), (-40.4, 12.0), (-40.4, 15.5), (-65.5, 15.5), (-65.5, 0.3), (-50.5, 0.3)]), 0, 9.0))
    # The North Building: the two-storey glass front on Third Street, the recessed glass ground floor, the concrete core.
    p.append(part(s.box(22.4, 59.1, -53.6, -44), 0, 11.5))
    p.append(part(s.box(22.4, 55, -44, -8), 0, 5.5))
    p.append(part(s.box(26.6, 45.6, -10, -5.7), 0, 13.5))
    # The aluminium band of the second storey, and the top gallery box cantilevered north over the plaza.
    p.append(part(s.box(24, 60, -44, -10), 5.5, 11.5))
    p.append(part(s.box(27, 65, -46, -14), 11.5, 19.5))
    o = [[22.1, -37.7], [22.1, -53.6], [59.1, -53.6], [59.1, -17.6], [45.6, -17.6], [45.6, -5.7], [26.6, -5.7],
         [26.6, -9.9], [22.6, -9.9], [22.6, 17.7], [16.6, 17.7], [16.6, 24.3], [10.7, 24.3], [10.7, 37.8], [-8.1, 37.8],
         [-8.1, 29.9], [-25.9, 29.9], [-25.8, 21.2], [-35.7, 21.2], [-35.7, 12.1], [-40.4, 12.0], [-40.4, 15.5],
         [-65.5, 15.5], [-65.5, 0.3], [-50.5, 0.3], [-50.5, -38.0], [-28.0, -38.0], [-28.0, -39.0], [-12.5, -39.0],
         [-12.5, -37.7]]
    # Its mark: the North Building's top box cantilevered over the band and the glass ground floor.
    mark = ['###########',
            '###########',
            '###########',
            '.#########.',
            '.#########.',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '###########']
    # Seen from the north-west, from Third Street and the plaza: the cantilever, and the 1927 front beyond it.
    return {'o': [s.ring(o)], 'p': p, 'v': 135, 'g': mark}
