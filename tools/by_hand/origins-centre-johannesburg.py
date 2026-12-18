"""Origins Centre, corner of Yale Road and Enoch Sontonga Avenue, Wits West Campus, Braamfontein, Johannesburg: the
museum Mashabane Rose Associates (Craig McClenaghan, Jeremy Rose) made in the old fine art studios known as "The
Wedge", opened in 2006; the new wing on its south side, in concrete, by the same architects, begun 2013, its basement
rock art archive opened 2019 (Wits; Mail & Guardian, 13 April 2006; Google Arts & Culture).

Which building: OpenStreetMap way 26327903 is named Origins Centre (with its Wikidata item, Q112764886, whose point
falls inside it, and the museum's Cafe Fino inside it). The record's pin stands on it. The Google and Esri satellite
views show it as four parallel bars running east-north-east, each about 9.6 m deep, stepped back at the west end
so the plan narrows toward the south-west. Each bar's roof carries north-facing solar panels and shows a narrow upright
strip along its south edge, read here as a one-way roof falling north with a high south side, the sawtooth that
south-lit art studios use (an inference, not published). The concrete new wing stands south of the bars, turned about
27 degrees to follow Enoch Sontonga Avenue, with a taller core block at its east end; neither is in OpenStreetMap.
The long hipped-roof block north of the museum (way 739519842, unnamed) carries an "origins centre" sign toward the M1
in the Commons photograph "Origins Centre and M1 highway.jpg", but OpenStreetMap and the cafe put the museum in the
bars, so it is left out.

Photographs seen: Commons "Origins centre 1.jpg" (a three-storey plastered wall with the sign over a door),
"Wits Origins Centre.jpg" (the Yale Road end: two tall storeys under a deep parapet with the sign), "Origins Centre
and M1 highway.jpg", "Origins centre 2.jpg" (the archive's bare concrete inside); Google and Esri satellite tiles.

Published: nothing in metres. Estimated: the bars' plan from OpenStreetMap's outline (54.9 m by 38.5 m, square
corners), their west ends from its steps and the imagery; the bars' height, about 9.5 m at the north edge and 11.5 m
at the high south edge, from the three storeys in the photographs; the new wing (about 19 m by 10.5 m, 15 m high)
and its core (17 m) from the satellite views and their lean; the two low blocks at the south-west corner (5 and 7 m).

`along` runs east-north-east along the bars from the outline's north-west corner (bearing 73.9); `out` runs
south-south-east across them, toward Enoch Sontonga Avenue.
"""

NW = (-26.1929102, 28.0279915)     # the outline's north-west corner, as OpenStreetMap maps it (lat, lon)
BEARING = 73.9
FALL = (BEARING - 90) % 360        # the bars' roofs fall north, toward bearing 343.9


def draw(h):
    s = h.site(BEARING, *NW)
    part = h.part
    p = []
    # The four studio bars, from the north; each starts further east, as the outline's steps show.
    bars = [(0.0, 0.0, 9.6), (3.3, 9.6, 19.2), (13.9, 19.2, 28.9), (22.8, 28.9, 38.5)]
    for a0, o0, o1 in bars:
        # The walls to the low north eave, then the one-way roof rising south to the high clerestory edge.
        p.append(part(s.box(a0, 54.9, o0, o1), 0, 9.5))
        p.append([[s.box(a0, 54.9, o0, o1)], 9.5, 11.5, 2.0, 'skillion', FALL, 0])
    # The low blocks in the steps at the south-west.
    p.append(part(s.box(3.3, 13.9, 19.2, 24.0), 0, 5.0))
    p.append(part(s.box(14.0, 22.8, 28.9, 37.0), 0, 7.0))
    # The new wing: a concrete block turned to the avenue, built against the south bar, and its taller core.
    w = h.site(BEARING + 27, *s.at(35.6, 45.3)[::-1])
    wing = w.box(-9.5, 9.5, -5.25, 5.25)
    p.append(part(wing, 0, 15.0))
    core = s.box(46.5, 54.9, 38.5, 46.0)
    p.append(part(core, 0, 17.0))
    o = [s.ring([(0.0, 0.0), (54.9, 0.0), (54.9, 38.5), (22.8, 38.5), (22.8, 31.0), (13.9, 31.0), (13.9, 21.9),
                 (3.3, 21.9), (3.3, 9.6), (0.0, 9.6)]), wing, core, s.box(14.0, 22.8, 31.0, 37.0)]
    # Its mark: the Yale Road end, four sawtooth bars with the new wing's block rising on the left.
    mark = ['###........',
            '###........',
            '####.#.#.#.',
            '###########',
            '###########',
            '###########',
            '###########']
    # Looking west-south-west from Yale Road at the bars' ends, the new wing at the left.
    return {'o': o, 'p': p, 'v': 240, 'g': mark}
