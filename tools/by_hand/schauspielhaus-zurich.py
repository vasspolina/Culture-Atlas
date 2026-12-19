"""Schauspielhaus Zuerich, Pfauen, Heimplatz (Chiodera & Tschudy, 1888/89; hall rebuilt by Fellner & Helmer 1899
and by Pfleghard & Haefeli 1926, with the new stage house; Schwarz & Gutmann 1976/77).

The theatre is a block with a show front on the Heimplatz: the Rämistrasse range, with a central pavilion under a tall
truncated hipped roof crowned by a statue of a muse with a peacock, and a round corner turret with a spire at each
end. Behind its arched entrance, a one-storey foyer link (1926) leads across the old courtyard to the hall of 1889
and the stage house of 1926. OpenStreetMap maps the front only as two flat blocks (way 276558284, "Schauspielhaus
Pfauen", Rämistrasse 34, which holds the pin, and way 276558279, Rämistrasse 36), and folds the hall and stage house
into one big block with the Zeltweg houses (way 276558281). Here the front range keeps the mapped outline, with the
mansard roofs, the pavilion and the two turrets on it; the hall and the stage house are drawn as separate volumes
behind it. The Hottingerstrasse and Zeltweg wings of the same block, and the low infills of the courtyard, are left out.
Sources: Wikimedia Commons photographs of the Heimplatz front (2008, 2013, September 2014, and one from the north-east);
the roof planes of the Swiss federal solar roof register (geo.admin.ch, ch.bfe.solarenergie-eignung-daecher), which
give where each roof face lies and how steep it is; the 1976/77 cross and long sections and the axonometric history
of the block in the city's 2024 competition brief for the Pfauen; the theatre's technical sheet (grid 16.40 m above
the stage). Published: the grid height and the stage's plan size. Estimated: every other height, scaled from the
sections (the front house's depth and the 16.40 m grid both give about 26 px to the metre) and checked against the
photographs: the cornice 14.5 m, the pavilion roof 20 m, the turrets 23 m, the foyer link 4 m, the hall 11.5 m at
its sides and 16.6 m at the top of its hipped middle, the stage house 21.5 m with a flat roof (the current roof
register shows one flat plane over the stage house and its rear annex; the 1976 section shows the annex lower).
`along` runs north-north-east (bearing 32) with the Rämistrasse front; `out` runs east-south-east, into the block.
The front stands at out = -12.3, from the Zeltweg corner at along = -12 to the Hottingerstrasse corner at along = 29.
"""


def draw(h):
    s = h.site(32.0, 47.37014, 8.54926)
    part = h.part
    p = []
    # The Rämistrasse range, from the mapped outlines: the south-west wing (with its return along the Zeltweg),
    # the pavilion in the middle, and the north-east wing (Rämistrasse 36).
    sw = s.ring([(-12.2, -12.1), (-1.5, -12.1), (-1.5, 1.7), (-6.0, 1.7), (-8.0, 8.8), (-19.0, 5.1),
                 (-17.1, -0.6), (-13.9, -10.8)])
    ne = s.ring([(15.2, -12.3), (27.4, -11.7), (29.4, -10.6), (32.3, 2.2), (19.8, 5.6), (18.9, 1.7), (15.2, 1.7)])
    p.append(part(sw, 0, 18.0, 3.5, 'mansard'))
    p.append(part(ne, 0, 18.0, 3.5, 'mansard'))
    # The pavilion: its body to the cornice, its tall roof over the front half, a lower roof behind.
    p.append(part(s.box(-1.5, 15.2, -12.7, 1.7), 0, 14.5))
    p.append(part(s.box(-1.5, 15.2, -12.7, -3.0), 14.5, 20.0, 5.5, 'hipped'))
    p.append(part(s.box(-1.5, 15.2, -3.0, 1.7), 14.5, 17.0, 2.5, 'mansard'))
    # The pediment over the arch, standing forward of the roof, and the statue on it.
    p.append(part(s.box(2.5, 11.2, -13.0, -11.4), 14.5, 17.5, 3.0, 'gabled'))
    p.append(part(s.box(6.2, 7.5, -12.0, -11.0), 17.5, 20.5))
    # The two round corner turrets: drums from the first floor, spires above the roofline.
    for a, o in ((-13.2, -11.2), (28.4, -10.9)):
        p.append(part(s.circle(a, o, 2.1, 16), 4.5, 16.5))
        p.append(part(s.circle(a, o, 2.1, 16), 16.5, 23.0, 6.5, 'cone'))
    # The one-storey foyer link of 1926, across the old courtyard.
    p.append(part(s.ring([(-6.0, 1.7), (15.2, 1.7), (18.0, 13.1), (-9.2, 12.6), (-8.0, 8.8)]), 0, 4.0))
    # The hall of 1889 (rebuilt 1926): its sides under mansards, its middle raised, hipped over the back half.
    p.append(part(s.box(-6.0, 20.0, 12.7, 36.3), 0, 11.5, 1.5, 'mansard'))
    p.append(part(s.box(1.6, 12.5, 12.7, 24.8), 11.5, 12.5))
    p.append(part(s.box(0.4, 13.4, 24.8, 36.3), 11.5, 16.6, 3.6, 'hipped'))
    # The stage house of 1926, the tallest part, at the back of the block.
    p.append(part(s.box(-1.7, 14.6, 36.3, 52.9), 0, 21.5))
    outline = s.ring([(-12.2, -12.1), (15.2, -12.3), (27.4, -11.7), (29.4, -10.6), (32.3, 2.2), (19.8, 5.6),
                      (18.0, 5.9), (18.0, 12.7), (20.0, 12.7), (20.0, 36.3), (14.6, 36.3), (14.6, 52.9),
                      (-1.7, 52.9), (-1.7, 36.3), (-6.0, 36.3), (-6.0, 12.7), (-9.2, 12.6), (-8.0, 8.8),
                      (-19.0, 5.1), (-17.1, -0.6), (-13.9, -10.8)])
    # Its mark: the Heimplatz front, the pavilion with its statue and tall roof, the spired turrets at the ends.
    mark = ['#....#....#',
            '#...###...#',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '####...####',
            '####...####']
    # Seen from the Heimplatz, by the Kunsthaus, looking east-south-east at the front.
    return {'o': [outline], 'p': p, 'v': 122, 'g': mark}
