"""Kettle's Yard, Castle Street, Cambridge (University of Cambridge).

Four small cottages joined into one house by Jim and Helen Ede from 1956 to 1958. Leslie Martin and David Owers
extended the house in 1970. Jamie Fobert Architects reopened the whole in February 2018: two new galleries, a foyer
built out into the courtyard and an education wing of four storeys, one of them a basement, behind the rebuilt brick
terrace on Castle Street. A flat-topped brick gallery block stands at the terrace's north-west end, next to the
passage into the yard. Everything between Martin's extension and the street front was demolished for the 2018 work.

Sources: OpenStreetMap ways 146626438 (tagged "Kettle's Yard Gallery", but the cottages stand on it, with their bay
windows on its south side), 146626433 (the gabled link east of the cottages), 146626443 (the 1970 extension and the
2018 galleries and foyer, 518 m2) and 146626435 (tagged "Kettle's Yard House": the Castle Street terrace and the new
corner block). These line up with the Esri World Imagery aerial to about 2 m. The aerial shows long rooflight strips
on the gallery roof, and the sources say these follow Martin's rooflights. Photographs seen: Wikimedia Commons
"KettlesYard.jpg" and geograph 5905342 (the cottages from the lawn to the south, St Peter's spire behind, the round
turret and gabled link to the right), geograph 2199602 (the cottages' back from St Peter's churchyard), geograph 5905322
(Castle Street looking south-south-east, 24 August 2018: the three-storey terrace and the flat corner block), geograph
5905716 (the courtyard steps up to the house). Published: four cottages, a four-storey education wing, 4.4 m clear
height in the new galleries, which stand a few steps below the foyer (Studio International). Estimated from the
photographs: every height. Terrace eaves 9.5 m and ridge 12.5 m (three storeys of about 3 m), corner block 9 m, cottage
eaves 5 m and ridge 9 m, gallery roof 5.5 m with rooflights to 6.8 m. The long building on Northampton Street with
glazed clerestory gables (OSM 146626441) belongs to the Museum of Cambridge's site and is not drawn. Neither is the
Museum's own corner house.

Frames: `s` is h.site(139) at 52.2109, 0.1144: `along` runs south-east down Castle Street, `out` runs south-west away
from it. `c` is h.site(107) at the cottages' north-east back corner: `along` runs east-south-east down the cottage row,
`out` runs toward their front on the lawn.
"""

LAT, LON = 52.2109, 0.1144

COTTAGES = [(-22.9, 24.9), (-21.4, 24.1), (-19.5, 24.2), (-18.3, 22.5), (-17.3, 21.9), (-16.5, 22.4), (-15.6, 21.8),
            (-14.8, 20.4), (-13.6, 19.6), (-12.3, 20.4), (-11.4, 19.6), (-10.5, 17.0), (-11.3, 15.0), (-12.3, 12.7),
            (-23.5, 19.6), (-23.0, 20.6), (-24.8, 21.5)]
LINK = [(-9.6, 10.0), (-8.9, 11.9), (-5.3, 18.7), (-7.7, 20.1), (-9.3, 16.5), (-10.5, 17.0), (-11.3, 15.0),
        (-12.3, 12.7), (-11.1, 12.2), (-11.3, 11.0)]
GALLERIES = [(15.7, 20.6), (17.6, 2.3), (17.9, -3.9), (-1.8, -3.0), (-2.1, 1.5), (-6.4, 1.1), (-7.5, 3.5), (-4.3, 3.7),
             (-4.9, 10.6), (-5.2, 12.2), (-8.9, 11.9), (-5.3, 18.7), (-7.7, 20.1), (-7.0, 22.0), (-4.7, 23.0),
             (-2.1, 18.4), (0.1, 18.7)]
STREET = [(19.9, -15.5), (19.0, -4.7), (-1.3, -4.5), (-3.7, -4.5), (-3.9, -0.7), (-2.5, 0.5), (-7.1, -0.7),
          (-7.2, -10.1), (-6.9, -15.4), (6.6, -15.6)]


def draw(h):
    s = h.site(139, LAT, LON)
    part = h.part
    p = []
    o = [s.ring(COTTAGES), s.ring(LINK), s.ring(GALLERIES), s.ring(STREET)]

    # The cottages: a long two-storey row under a steep tiled roof, a lower wing at the west end, one chimney.
    c = h.site(107, *reversed(s.at(-12.3, 12.7)))
    p.append(part(c.box(-10.5, 0, 0, 5.6), 0, 9.0, 4.0, 'gabled'))
    p.append(part(c.box(-14.6, -10.5, 0, 5.6), 0, 7.0, 3.0, 'gabled'))
    p.append(part(c.box(-6.4, -5.4, 2.3, 3.3), 7.0, 10.3))
    # The round turret at the cottages' east end and the gabled link beyond it, its gable toward the lawn.
    p.append(part(c.circle(0.9, 5.2, 1.4, 16), 0, 6.6, 1.0, 'cone'))
    p.append(part(c.box(0.2, 4.6, -1.0, 6.8), 0, 8.2, 3.0, 'gabled'))

    # The 1970 extension and the 2018 galleries and foyer, under one roof with long rooflight strips.
    p.append(part(s.ring(GALLERIES), 0, 5.5))
    for o0, o1 in ((-1.6, 0.6), (5.8, 8.4), (12.0, 14.2)):
        p.append(part(s.box(-2.5, 15.5, o0, o1), 5.5, 6.8, 1.0, 'gabled'))

    # Castle Street: the rebuilt three-storey brick terrace (the education wing behind it), and the flat corner block.
    p.append(part(s.box(-0.8, 19.6, -15.5, -4.6), 0, 12.5, 3.0, 'gabled'))
    for a in (3.0, 10.5, 18.0):
        p.append(part(s.box(a - 0.6, a + 0.6, -11.0, -9.0), 11.0, 13.8))
    p.append(part(s.box(-7.1, -0.8, -15.4, -1.0), 0, 9.0))

    # Its mark: the cottage row from the lawn, steep roof with a dormer and a chimney, bay windows below.
    mark = ['....#......',
            '....#......',
            '..#######..',
            '.####.####.',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#..##.##..#',
            '#..##.##..#',
            '###########']
    # Seen from the lawn to the south-south-west, looking north-north-east at the cottages' front.
    return {'o': o, 'p': p, 'v': 17, 'g': mark}
