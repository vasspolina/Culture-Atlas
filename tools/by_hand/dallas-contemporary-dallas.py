"""Dallas Contemporary, 161 Glass Street, Dallas Design District.

A brick industrial building, once a metal workshop that made sprinkler systems, built up in three parts over the years.
Edward Baum (formerly dean of architecture at UT Arlington) converted it for the museum in 2009-10 (Texas TDLR
renovation record, Aug 2009 to Mar 2010). Published: about 37,000 sq ft on a 2.3-acre site (Art&Seek, 2009;
the museum's own figure).

Sources: OpenStreetMap way 465671555 (named Dallas Contemporary, 161 Glass Street; its outline is kept as `o` and the
parts are fitted to it); Esri World Imagery at zoom 19, which shows the roof split into a north-west block with
scattered plant, a south-west wing with linear skylights, two lower roof panels at the south-east end with a diagonal
edge along Glass Street, and a corrugated canopy over the entrance court; the Wikimedia Commons photograph
"DallasContemporary_Exterior.jpg" (seen through artgeek.io), taken from the south-east parking lot: the tall brick
end of the south-west wing with two glazed overhead doors and a clerestory band, a mural on its long side, the
open steel canopy on raking posts, and a lower brick range to the right.

Heights are estimates: none is published. South-west wing about 8.5 m (the wall is about twice the overhead door);
the north-west block 7.5 m (nothing shows above the wing's parapet in the photograph); the south-east range about
5.5 m; the canopy about 6.5 m; the loading strip at the north-west end 4.5 m.

Frame: `along` runs south-east (bearing 122) with the long sides, from the pin; `out` runs south-west, towards the
parking strip and the mural side.
"""


def draw(h):
    s = h.site(122)
    P = h.part
    outline = s.ring([(-23.5, -29.9), (-23.2, -19.5), (65.5, -19.4), (65.8, -15.4), (57.7, 0.3), (43.0, 0.6),
                      (42.7, 15.3), (30.3, 15.2), (30.1, 30.1), (-31.1, 30.4), (-30.9, 8.3), (-34.1, 8.3),
                      (-34.5, -19.4), (-30.5, -19.4), (-30.8, -29.8)])
    # the OSM ring has a small spur at its north end (along -31..-23, out -30..-19): a lean-to, kept low
    parts = [
        # north-west block (scattered rooftop plant)
        P(s.box(-30.9, 29.5, -19.4, 10), 0, 7.5),
        # south-west wing, the galleries' skylit range, tall brick end on the parking lot
        P(s.box(-31.0, 30.1, 10, 30.2), 0, 8.5),
        # loading strip along the north-west end
        P(s.ring([(-34.5, -19.4), (-30.9, -19.4), (-30.9, 8.3), (-34.1, 8.3)]), 0, 4.5),
        # lean-to spur at the north corner
        P(s.ring([(-30.8, -29.8), (-23.5, -29.9), (-23.2, -19.5), (-30.5, -19.4)]), 0, 4.0),
        # lower south-east range, two roof panels, diagonal edge along Glass Street
        P(s.ring([(29.5, -19.4), (65.5, -19.4), (65.8, -15.4), (57.7, 0.3), (43.0, 0.6), (29.5, 0.6)]), 0, 5.5),
        P(s.box(29.5, 42.8, 0.6, 3.5), 0, 5.5),
        # plant penthouse on the wing, near its south-east end
        P(s.box(18, 24, 14, 19), 8.5, 10.0),
        # open steel canopy over the entrance court
        P(s.box(28.0, 44.0, 2.0, 15.3), 6.2, 6.6),
    ]
    for a, o in [(31.0, 14.5), (37.0, 14.5), (43.0, 14.5), (43.0, 8.5)]:
        parts.append(P(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, 6.2))
    return {
        'o': [outline],
        'p': parts,
        'v': 320,
        'g': [
            '...........',
            '#####......',
            '#...#######',
            '#####.#..#.',
            '#...##.#.#.',
            '#.#.##..#.#',
            '#.#.##..#.#',
            '###########',
        ],
    }
