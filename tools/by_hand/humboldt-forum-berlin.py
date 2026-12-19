"""Humboldt Forum in the Berlin Palace, Berlin (Franco Stella, 2013 to 2020; the north, south and west Baroque fronts
after Andreas Schlueter, 1698 to 1716, the west portal after Eosander, 1713, the dome after Stueler, 1845 to 1854).

OpenStreetMap outlines the palace well (relation 3007958, "Berliner Schloss": the four-wing block with the Passage and
the Schlueterhof as holes, the Eosander portal projecting on the west front) but stands it all at an estimated 32 m,
with the dome as one octagon to 48 m and a dome to 64 m. Here the mapped outline and courts are kept; the wings stand to
the balustrade, the glass-roofed Foyer is set in as its own lower volume, and the dome is redrawn from photographs
(Wikimedia Commons: "Berlin-Mitte Stadtschloss asv2023-10 (cropped)", the north and west fronts from the
Schlossbruecke; "Das Humboldtforum. Zwischen Tag und Nacht", the north front from the Altes Museum; the Passage, 2025;
the Foyer, 2021). The two low buildings on the roof (the restaurant Baret and the south machine house) stand beside the
Foyer roof, inside the roof terrace.

Published (Humboldt Forum architecture press pack, 2020; roof terrace press release, 2021): four wings, four main
floors; the cross on the dome 70 m above the street; the Passage about 17 by 77 m, running north-south between Portal 4
and Portal 2; the Foyer a cube of about 35 m under a steel and glass roof; the Schlueterhof about 50 by 80 m; the roof
terrace at about 30 m, 1,800 square metres, with a flat restaurant building and a south machine house.
Estimated from the photographs (the dome scaled to the published 70 m): the balustrade 30 m; the Eosander portal's
attic 31.5 m; the square base of the dome to 32.5 m; the octagonal drum to 44.5 m and its balustrade to 46.5 m, about
28 m across (the mapped octagon); the dome 23.6 m across (the mapped circle) to 58.5 m; the lantern to 63 m, its cap to
66 m, the cross to 70 m; the Foyer roof 28.5 m; the restaurant and the machine house about 4.5 m above the roof, placed
from OpenStreetMap's roof parts and the view from the Lustgarten.

`along` runs east-north-east (52.3 degrees) along the Schlossplatz (south) front, from the south-west corner
(along = 0) to the Spree corner (along = 178); `out` runs square to it, negative towards the Lustgarten, so the north
front lies at out = -108 to -117. The west front with the Eosander portal and the dome is at along = 0; the Foyer lies
at along 26 to 57, the Passage at 72 to 90, the Schlueterhof at 103 to 157.
"""


def draw(h):
    s = h.site(52.3, 52.516334, 13.40108)
    part = h.part

    # The mapped outline (OpenStreetMap relation 3007958), the Passage and the Schlueterhof.
    outline = [[13.40108, 52.516334], [13.400745, 52.51661], [13.400741, 52.516608], [13.400726, 52.516616],
               [13.400702, 52.516621], [13.400676, 52.516617], [13.400544, 52.516726], [13.400414, 52.516834],
               [13.400426, 52.51685], [13.400425, 52.516865], [13.400419, 52.516875], [13.400424, 52.516877],
               [13.40006, 52.517177], [13.400523, 52.517382], [13.400546, 52.517363], [13.401542, 52.5178],
               [13.401634, 52.517844], [13.402069, 52.518036], [13.402082, 52.518025], [13.402131, 52.518047],
               [13.402118, 52.518058], [13.402209, 52.518098], [13.403157, 52.517314], [13.403084, 52.517282],
               [13.403071, 52.517292], [13.403, 52.51726], [13.40302, 52.517245], [13.403045, 52.517241],
               [13.403058, 52.517232], [13.403065, 52.517217], [13.403051, 52.517199], [13.403028, 52.517192],
               [13.403004, 52.517194], [13.402714, 52.517064], [13.402733, 52.517048], [13.402646, 52.517009],
               [13.402626, 52.517025], [13.402594, 52.51701], [13.402613, 52.516994], [13.402526, 52.516955],
               [13.402507, 52.516971], [13.402144, 52.516805], [13.402163, 52.51679], [13.402086, 52.516755],
               [13.402067, 52.51677], [13.402, 52.51674], [13.402019, 52.516724], [13.401942, 52.51669],
               [13.401923, 52.516706], [13.401332, 52.516441], [13.401327, 52.516444], [13.40108, 52.516334]]
    passage = [[13.401971, 52.516931], [13.401774, 52.516843], [13.401096, 52.517406], [13.401295, 52.517494],
               [13.401971, 52.516931]]
    schlueterhof = [[13.402177, 52.516981], [13.401446, 52.517594], [13.40166, 52.517687], [13.401716, 52.517644],
                    [13.401923, 52.517734], [13.401871, 52.51778], [13.402074, 52.517866], [13.402255, 52.517714],
                    [13.402206, 52.517692], [13.402463, 52.517479], [13.402511, 52.5175], [13.402798, 52.51726],
                    [13.402591, 52.517168], [13.402538, 52.517211], [13.402332, 52.51712], [13.402382, 52.517075],
                    [13.402177, 52.516981]]
    # The Foyer under its glass roof (OpenStreetMap's glass roof part).
    foyer = s.ring([(26.6, -71.5), (25.8, -40.5), (56.6, -39.7), (57.4, -70.7)])

    # The four wings and the cross wings, to the balustrade, around the Passage, the Schlueterhof and the Foyer.
    p = [[[outline, passage, schlueterhof, foyer], 0, 30.0, 0, '', None, 0]]
    p.append(part(foyer, 0, 28.5))
    # On the roof terrace: the south machine house and the restaurant Baret on the north side of the Foyer roof.
    p.append(part(s.ring([(23.2, -20.6), (25.6, -18.4), (50.8, -17.7), (51.4, -36.2), (23.7, -37.0)]), 30.0, 34.5))
    p.append(part(s.box(24.0, 51.0, -75.0, -93.0), 30.0, 34.5))
    # The Eosander portal's attic on the west front, and the square base of the dome behind it.
    p.append(part(s.box(-2.4, 4.0, -43.0, -73.5), 30.0, 31.5))
    p.append(part(s.box(-1.5, 24.0, -41.5, -71.0), 30.0, 32.5))
    # The octagonal drum (the mapped octagon) and its balustrade.
    octagon = [(-1.5, -62.6), (5.5, -70.2), (16.5, -70.2), (23.8, -61.9), (23.4, -50.3), (16.1, -42.4), (4.9, -42.9),
               (-1.9, -51.2)]
    cx, cy = 11.0, -56.4
    p.append(part(s.ring(octagon), 32.5, 44.5))
    p.append(part(s.ring([(cx + (a - cx) * 0.95, cy + (o - cy) * 0.95) for a, o in octagon]), 44.5, 46.5))
    # The dome, the lantern with its cap, and the cross.
    p.append(part(s.circle(10.8, -56.4, 11.8), 46.5, 58.5, 12.0, 'dome'))
    p.append(part(s.circle(10.8, -56.4, 2.9, 16), 58.5, 63.0))
    p.append(part(s.circle(10.8, -56.4, 3.1, 16), 63.0, 66.0, 3.0, 'dome'))
    p.append(part(s.box(10.5, 11.1, -56.1, -56.7), 66.0, 70.0))
    # Its mark: the long Lustgarten front with the dome rising at its west end.
    mark = ['........#..',
            '.......###.',
            '......#####',
            '......#####',
            '......#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Schlossbruecke, looking east at the west front, the Eosander portal and the dome.
    return {'o': [outline, passage, schlueterhof], 'p': p, 'v': 80, 'g': mark}
