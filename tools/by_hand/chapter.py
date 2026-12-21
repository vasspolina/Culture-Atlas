"""Chapter, Market Road, Canton, Cardiff: the former Canton High School (red-brick Edwardian school, about 1905-07; an
arts centre since 1971), remodelled by Ash Sakula Architects in 2009, who added the storey-high light box over the
south entrance.

Sources: OpenStreetMap's footprint (way 86251053, named Chapter, kept as the outline: it matches the aerial view);
Bing aerial imagery (the roofs: the flat solar-panelled ranges on Market Road and in the middle, two flat brown-roofed
blocks to the north-east, the small hipped hall roof behind the entrance, the pitched slate roofs of the east wing);
photographs of the south front on Wikimedia Commons ("Chapter Arts Centre (2020).jpg", "Chapter Arts Centre, Canton,
Cardiff.jpg" (2018), "Chapter Arts in Cardiff.jpg" (2006, before the light box), "ChapterArtsCentre.JPG" (2008));
DCFW and Wikipedia for the two entrances (south to the piazza, north to the car park) and the light box. The south
front, from the left: the south-west wing with a steep slate roof and a chimney on its east gable, the recessed
entrance range with the light box (an 18 m screen over a glazed ground floor, the CHAPTER letters on top at its left),
and a taller flat-topped two-storey block. No heights are published: all of them are estimates from the photographs
(about 4.5 m to the light box, 10 m to its top, 10.8 m to the right block's parapet, 9.5 m eaves and 13.8 m ridge on
the gabled wing). The north, east and Market Road sides are drawn from the aerial view only; their heights (two
storeys, 8 to 12.5 m) are guesses. `along` runs with the south front, from Market Road east (bearing 66); `out` runs
square to it, towards the piazza (bearing 156); the entrance face stands at out = 13.7.
"""


def draw(h):
    s = h.site(66)
    part = h.part
    box = s.box
    p = []
    # Market Road range: two storeys, flat roof with solar panels.
    p.append(part(box(-27.8, -16.7, -22.2, 11.0), 0, 9.5))
    # The south-west wing: walls, a hipped roof behind and a steep gabled cross roof whose east gable faces the piazza.
    p.append(part(box(-27.7, -15.7, 11.0, 23.4), 0, 9.5))
    p.append(part(box(-27.7, -15.7, 11.0, 18.0), 9.5, 13.2, 3.7, 'hipped'))
    p.append(part(box(-27.7, -15.7, 16.0, 23.4), 9.5, 13.8, 4.3, 'gabled'))
    p.append(part(box(-16.7, -15.8, 19.2, 20.2), 12.5, 15.2))       # chimney on the gable's apex
    # The entrance range: glazed ground floor, the light box on top, the CHAPTER letters at its left.
    p.append(part(box(-15.7, 1.4, 4.7, 13.7), 0, 4.6))
    p.append(part(box(-15.7, 1.4, 4.7, 14.1), 4.6, 10.0))
    p.append(part(box(-13.4, -8.6, 13.5, 13.9), 10.0, 11.1))
    p.append(part(box(-16.7, 2.0, -2.0, 4.7), 0, 8.5))               # flat roofs with rooflights behind it
    # The taller block right of the entrance, its low neighbour, and the hall with its hipped roof.
    p.append(part(box(1.4, 10.0, 3.0, 17.4), 0, 10.8))
    p.append(part(box(10.0, 17.7, 13.0, 18.1), 0, 4.5))
    p.append(part(box(10.0, 13.0, 3.8, 13.0), 0, 6.0))
    p.append(part(box(13.0, 27.7, 3.8, 13.0), 0, 7.5))
    p.append(part(box(13.0, 27.7, 3.8, 13.0), 7.5, 11.3, 3.8, 'hipped'))
    p.append(part(box(9.5, 33.5, 1.6, 3.8), 0, 5.5))                 # the low link along the hall's back
    # The middle: the solar-panelled flat range, and two flat brown-roofed blocks to the north-east.
    p.append(part(box(-16.7, 9.9, -24.5, -2.0), 0, 9.5))
    p.append(part(box(2.0, 9.9, -2.0, 1.6), 0, 9.5))
    p.append(part(box(9.9, 23.6, -24.6, -8.0), 0, 12.5))
    p.append(part(box(9.9, 23.6, -8.0, 1.6), 0, 11.0))
    # The east wing: pitched slate roofs, one across and one long one down the east side.
    p.append(part(box(23.6, 33.5, -7.0, 1.6), 0, 8.0))
    p.append(part(box(23.6, 33.5, -7.0, 1.6), 8.0, 11.5, 3.5, 'hipped'))
    p.append(part(box(33.5, 44.8, -13.9, 12.5), 0, 8.5))
    p.append(part(box(33.5, 44.8, -13.9, 12.5), 8.5, 13.0, 4.5, 'hipped'))
    p.append(part(box(27.7, 33.5, 3.8, 11.7), 0, 5.0))
    # The ground the building covers, as OpenStreetMap outlines it, in (along, out).
    ring = [(-15.7, 15.9), (-16.8, 16.0), (-16.7, 13.7), (1.4, 13.7), (1.4, 17.4), (10.6, 17.2), (10.6, 18.1),
            (17.7, 18.1), (17.6, 13.0), (27.7, 13.0), (27.9, 11.6), (30.5, 11.8), (30.5, 5.4), (33.0, 5.6),
            (32.7, 12.3), (44.3, 12.8), (44.5, 6.4), (45.0, -13.8), (33.5, -14.1), (33.4, -6.7), (23.6, -7.1),
            (23.6, -24.6), (-17.0, -24.3), (-16.9, -22.4), (-27.9, -22.2), (-27.7, 23.6), (-15.7, 23.2)]
    o = s.ring(ring)
    # Its mark: the south front, the chimneyed gable at left, the light box's frame in the middle, the block at right.
    mark = ['..#........',
            '.###.......',
            '####....###',
            '###########',
            '####....###',
            '####....###',
            '###########',
            '#.##.#.#.##',
            '###########']
    # Seen from the piazza and Market Place: the camera looks north-north-west at the south front.
    return {'o': [o], 'p': p, 'v': 336, 'g': mark}
