"""Solomon Islands National Museum, Mendana Avenue, Honiara: a compound of low single-storey buildings in the former
Coronation Gardens, opposite the Mendana Hotel. The first stage was built in 1968 with a Calouste Gulbenkian Foundation
grant (Solomon Islands Historical Encyclopaedia); the museum building with library, collections and media room was
given by the Government of Japan and opened on 12 November 1999 (Pacific Wrecks), and the library was refurbished in 2022.

There is no mapped file for this record. OpenStreetMap maps the compound as a landuse area named "National Museum"
(way 764101584, about 70 m along the avenue and 105 m deep) with seven plain building outlines inside it and no
heights; those outlines are kept here as MAPPED. Sources for the massing: Wikimedia Commons "Honiara Museum, Mendana
Ave Honiara.jpg" (the street front: a red timber wall and a thatched gatehouse, trees), "Honiara National Museum.jpg"
(a white rendered gallery with a low-pitched roof and brown fascia, a thatched custom house beyond),
"Honiara open air theater, Museum Grounds.jpg" (the auditorium: a long hall under a tall thatched hipped roof, two
thatched gables over a raised stage on its long side, a thatched open shed beside it), the Pacific Wrecks photograph
of the gallery on the avenue (a thatched roof with a red gable to the street), and Bing aerial imagery, which shows
the same seven roofs plus three that OpenStreetMap leaves out: a grey-roofed block beside the street gallery, a long
dark thatched house south of the long grey gallery, and the stage canopy on the auditorium's north side. Their plans
were read off the aerial, which sits about 3 m north of the OpenStreetMap outlines; that shift is taken out.

Nothing about heights is published. Estimated from the photographs: walls 3 to 4 m; the street gallery's thatch rises
to about 8 m, the auditorium's to about 10 m on 4 m walls; the metal-roofed galleries and offices reach 5 to 5.5 m.
The small custom houses scattered on the lawns and the gatehouse are left out.

`along` runs a little south of east (bearing 97), with the long gallery and the auditorium; `out` runs a little west of
south, from Mendana Avenue (out = about -15) into the compound. The pin, like OpenStreetMap's museum node, stands on
the thatched gallery on the avenue.
"""

MAPPED = {
    'street': [[159.9542215, -9.4310125], [159.9543239, -9.4310239], [159.954305, -9.4311906], [159.9542025, -9.4311793], [159.9542215, -9.4310125]],
    'west': [[159.9539797, -9.4310647], [159.9539663, -9.4312118], [159.9540621, -9.4312203], [159.9540755, -9.4310732], [159.9539797, -9.4310647]],
    'long': [[159.9540187, -9.4312812], [159.9544144, -9.4313304], [159.9544012, -9.4314338], [159.9540054, -9.4313846], [159.9540187, -9.4312812]],
    'east1': [[159.954425, -9.4311701], [159.9545081, -9.4311786], [159.9544991, -9.4312646], [159.9544159, -9.4312561], [159.954425, -9.4311701]],
    'east2': [[159.9544515, -9.4313809], [159.9545227, -9.4313854], [159.9545165, -9.4314811], [159.9544453, -9.4314766], [159.9544515, -9.4313809]],
    'office': [[159.9540353, -9.4316893], [159.9540406, -9.4314871], [159.9541165, -9.431489], [159.9541112, -9.4316912], [159.9540353, -9.4316893]],
    'hall': [[159.9541079, -9.4317669], [159.9544364, -9.4317308], [159.9544503, -9.4318543], [159.9542633, -9.431873], [159.9541218, -9.4318903], [159.9541079, -9.4317669]],
}


def draw(h):
    s = h.site(97)
    P = h.part
    p = []
    # the thatched gallery on the avenue: gable end to the street, red gable under the thatch
    p.append(P(MAPPED['street'], 0, 8.0, 5.0, 'gabled'))
    # the grey-roofed block beside it (from the aerial)
    p.append(P(s.box(6.0, 17.8, -14.5, 3.0), 0, 5.0, 1.8, 'hipped'))
    # west office, long grey gallery, two small blocks on the east side, the north-south office
    p.append(P(MAPPED['west'], 0, 5.0, 1.8, 'gabled'))
    p.append(P(MAPPED['long'], 0, 5.5, 2.0, 'gabled'))
    p.append(P(MAPPED['east1'], 0, 5.0, 1.8, 'hipped'))
    p.append(P(MAPPED['east2'], 0, 5.0, 1.8, 'gabled'))
    p.append(P(MAPPED['office'], 0, 5.0, 1.8, 'gabled'))
    # the long dark thatched house south of the grey gallery (from the aerial)
    p.append(P(s.box(-0.4, 20.3, 33.0, 41.0), 0, 6.0, 3.0, 'gabled'))
    # the auditorium: 4 m walls under a tall thatched hipped roof
    p.append(P(MAPPED['hall'], 0, 10.0, 6.0, 'hipped'))
    # the stage on its north side (from the aerial and the photograph): a deck, a thatched canopy over it, and two
    # thatched gables rising from the canopy into the hall's roof
    p.append(P(s.box(4.5, 16.5, 54.0, 64.5), 0, 0.8))
    p.append(P(s.box(4.5, 16.5, 52.0, 64.5), 2.6, 4.2, 1.4, 'gabled'))
    for a0, a1 in ((5.5, 9.8), (11.2, 15.5)):
        p.append(P(s.box(a0, a1, 59.0, 68.0), 0, 7.0, 2.6, 'gabled'))
    o = [q[0][0] for q in p if q[1] == 0]
    return {'o': o, 'p': p, 'v': 180,
            'g': ['.....#.....',
                  '....###....',
                  '...#####...',
                  '..###.###..',
                  '.###...###.',
                  '###.....###',
                  '..#.###.#..',
                  '..#.#.#.#..',
                  '..#.#.#.#..',
                  '..#.#.#.#..',
                  '###########']}
