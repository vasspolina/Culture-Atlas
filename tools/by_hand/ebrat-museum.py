"""Ebrat Museum, the former Joint Committee (Komiteh) prison, later Towhid Prison, Yarjani Street, Tehran (built with
German engineers in the 1930s, opened 1937; a museum since the early 2000s).

OpenStreetMap maps it as one block named "موزه عبرت" at a default 35 m. Esri World Imagery shows the plan: a round
drum of cells about 26 m across round an open circular court about 11 m across, with wings radiating from it to the
northwest, the north, the east (to a range along Yarjani Street with its own small court) and the east-southeast.
Courtyard photographs (Wikimedia Commons, "Ebrat Museum (020).jpg") show the drum as a ground floor and two galleried
floors, open to the sky. Positions are measured on the imagery (z19, about 0.24 m a pixel) and agree with the mapped
outline to about 3 m; the outline is OpenStreetMap's. No heights are published: three storeys, about 12 m, for the drum
and the old wings, and less for the Yarjani Street range and the bright-roofed southeast wing, are estimates.
`along` runs east, `out` runs south, from the middle of the court.
"""

OUTLINE = [
    (51.4188469, 35.6869829), (51.419133, 35.6868684), (51.4191878, 35.6869784), (51.4190926, 35.6870118),
    (51.4189818, 35.6870526), (51.4189274, 35.6870775), (51.4189416, 35.6871193), (51.4190337, 35.6871476),
    (51.41907, 35.6870905), (51.4191991, 35.6870541), (51.4191883, 35.6871949), (51.4191687, 35.6872313),
    (51.4191784, 35.6872664), (51.4191573, 35.6874084), (51.418999, 35.6874242), (51.419002, 35.6873703),
    (51.4189631, 35.6872366), (51.4188308, 35.6871943), (51.418919, 35.6874175), (51.4187799, 35.6874341),
    (51.4187041, 35.6872164), (51.4185074, 35.6874357), (51.4184045, 35.6873632), (51.4184486, 35.6873264),
    (51.4185809, 35.6871629), (51.4185362, 35.6871584), (51.4185354, 35.6870261), (51.4186058, 35.6870089),
    (51.4186991, 35.6869482), (51.418748, 35.6869467), (51.4188078, 35.686961), (51.4188469, 35.6869829),
]


def draw(h):
    s = h.site(90, 35.687064, 51.418715)
    part = h.part
    p = []
    # The drum: a ring of cells round the open court, ground floor and two galleries, in two halves.
    p.append(part(s.arc(0, 0, 5.7, 13.0, 0, 180), 0, 12.0))
    p.append(part(s.arc(0, 0, 5.7, 13.0, 180, 360), 0, 12.0))
    # The northwest wing.
    p.append(part(s.ring([(-29.1, -31.5), (-19.0, -38.0), (-6.5, -9.0), (-11.0, -5.5)]), 0, 12.0))
    # The north wing, widening to its end.
    p.append(part(s.ring([(2.0, -38.0), (15.4, -38.0), (8.0, -9.0), (-1.0, -10.0)]), 0, 12.0))
    # The short east wing to the Yarjani Street range.
    p.append(part(s.ring([(8.0, -8.5), (22.2, -16.6), (28.7, -7.7), (10.5, -1.5)]), 0, 11.0))
    # The Yarjani Street range: a north range, an east range on the street and a deep middle block, round a small court.
    p.append(part(s.box(23.4, 42.8, -40.0, -38.3), 0, 10.0))
    p.append(part(s.box(38.4, 42.8, -38.3, 0.4), 0, 10.0))
    p.append(part(s.ring([(22.5, -31.9), (38.4, -31.9), (38.4, 0.4), (28.8, -2.0), (21.0, -2.5)]), 0, 10.0))
    p.append(part(s.box(23.4, 27.9, -38.3, -31.9), 0, 10.0))
    # The east-southeast wing, with the bright flat roof.
    p.append(part(s.ring([(10.0, 2.0), (18.2, 1.6), (44.5, 11.7), (38.0, 23.0), (9.0, 9.0)]), 0, 9.0))
    return {
        'o': [[list(c) for c in OUTLINE]],
        'p': p,
        'v': 0,
        'g': [
            '#..##......',
            '##.##......',
            '.#.##..###.',
            '.####..###.',
            '..####.###.',
            '.##..####..',
            '.#....#....',
            '.##..####..',
            '..####..##.',
            '.......###.',
            '........#..',
        ],
    }
