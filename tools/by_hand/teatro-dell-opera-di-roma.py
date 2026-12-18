"""Teatro dell'Opera di Roma, formerly Teatro Costanzi (Achille Sfondrini, 1879 to 1880; rebuilt outside by Marcello
Piacentini 1926 to 1928, front redone by him 1956 to 1960).

There is no mapped file for it. The outline is OpenStreetMap's way 201389491 ("Teatro dell'Opera", wikidata Q1050350),
taken from the OSM API and copied here. It matches the Esri satellite view closely: a block about 63 by 80 m between
Via Firenze (west) and Via Torino (east). Its front faces Piazza Beniamino Gigli to the south-south-east. The entrance
moved there from Via Firenze in 1928 (it.wikipedia), so the stage still lies across the building, east of the
auditorium. Seen from the piazza (Wikimedia Commons, 2021, 2016 and 2022 views): a travertine block with eight tall
windows over a pillared portico with a terrace on top, and lower brick wings on either side. Seen from above (Esri):
the round tiled roof of the auditorium with a lantern in the middle, and to the east the flat stage roof with rows of
smoke vents. No heights are published. These are estimated: the front block 23.6 m, the wings 20 m and the portico 8.4 m,
all scaled from the frontal photograph with the front taken as 60 m (that width is from OSM). The auditorium roof (eaves
22 m, top 28 m), the lantern (29.5 m) and the stage house (28 m) are guesses, kept low because none of them shows above
the front from the piazza. The dome's 32 m diameter and the stage's plan were measured on the satellite view.
`along` runs east-north-east along the front, from Via Firenze to Via Torino; `out` runs south-south-east, towards
the piazza. The front block stands between out = 24 and 33, the portico reaches out = 38.5, and the pin is at 0, 0.
"""

OUTLINE = [[12.4949684, 41.90103], [12.4948963, 41.9011319], [12.495029, 41.9011839], [12.49508, 41.9011118],
           [12.4953587, 41.901221], [12.495366, 41.9012239], [12.4954334, 41.9011287], [12.4956878, 41.9012284],
           [12.4959679, 41.9008271], [12.4958834, 41.9007944], [12.4959038, 41.9007656], [12.4958143, 41.9007305],
           [12.4958457, 41.9006862], [12.4957016, 41.9006297], [12.4955593, 41.900574], [12.4955279, 41.9006183],
           [12.4954515, 41.9005884], [12.4954351, 41.9006114], [12.4953282, 41.9005695], [12.4952637, 41.9006606],
           [12.4952371, 41.9006502], [12.4949684, 41.90103]]


def draw(h):
    s = h.site(62.3)
    part = h.part
    # The whole block to the height of the brick wings.
    p = [[[OUTLINE], 0, 20.0, 0, '', None, 0]]
    # The travertine front block, taller than the wings, with the attic carrying the bronze group.
    p.append(part(s.box(-19.0, 23.3, 24.0, 33.0), 0, 23.6))
    # The portico on its pillars, its roof the terrace in front of the eight tall windows.
    p.append(part(s.box(-11.9, 14.9, 33.0, 38.5), 0, 8.4))
    # Small hipped tile roofs over the two front corners and behind the foyer.
    p.append(part(s.box(-30.5, -20.0, 8.0, 20.0), 20.0, 23.0, 3.0, 'hipped'))
    p.append(part(s.box(20.0, 30.5, 10.0, 22.0), 20.0, 23.0, 3.0, 'hipped'))
    for a in (-19.4, -12.5, -5.0, 1.9):
        p.append(part(s.box(a - 2.6, a + 2.6, 4.5, 10.0), 20.0, 22.0, 2.0, 'hipped'))
    # The auditorium: a round drum under a low tiled dome, and the lantern over the painted ceiling.
    p.append(part(s.circle(-10.0, -10.0, 16.0), 20.0, 28.0, 6.0, 'dome'))
    p.append(part(s.circle(-10.0, -13.0, 5.5), 26.0, 29.5, 1.5, 'cone'))
    # The stage house east of it, flat-roofed with smoke vents.
    p.append(part(s.box(6.0, 24.0, -22.0, -2.0), 0, 28.0))
    # Its mark: the tall-windowed front block between the lower wings, the terrace and the portico below.
    mark = ['..#######..',
            '..#.#.#.#..',
            '###.#.#.###',
            '###.#.#.###',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # From the piazza, looking north-north-west at the front.
    return {'o': [OUTLINE], 'p': p, 'v': 332, 'g': mark}
