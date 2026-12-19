"""Yan'an Revolutionary Memorial Hall, Wangjiaping, Yan'an (new hall by Zhang Jinqiu and China Northwest Architecture
Design and Research Institute; the old hall demolished and building begun October 2006, opened 28 August 2009).

A long symmetrical stone front facing south over a 38,000 m2 plaza with Mao's statue, the hill behind: in the middle a
tall flat-topped block with seven tall cave-style arches over a broad flight of steps and the name in gold; either
side a long lower wing with rows of small windows over a low arcade; at each end a wing a little taller, running
forward to frame the plaza. Published: 222 m east to west, 78.5 m (or 119 m) north to south (Shaanxi Construction
Engineering Group; other pages), floor area 29,853 m2 (Wikipedia), three storeys, four in part, 23.85 m high (Yan'an
city gazetteer 1997-2010, as quoted in search results). From the photographs (Wikimedia Commons, "延安革命纪念馆正门.jpg",
the centre block and statue from the plaza; "宝塔 延安革命纪念馆 02.jpg", the arches and steps; "2023-10-09 延安革命纪念馆
Yan'an Revolutionary Memorial Hall 01.jpg" to "05.jpg", the whole front from the south end of the plaza), scaled by the
people on the steps: the centre block about 66 m wide and 25 m above the plaza, the side wings about two thirds of it
(16.5 m), the end wings about 19 m, the arcade under the side wings about 4.5 m, the steps about 3 m. The rear, which
no photograph I saw shows, is drawn at the side wings' height. The footprint is OpenStreetMap's outline (way 294916913,
named 延安革命纪念馆, traced from Bing): 230 m by 120 m, an E plan with the centre block and the two end wings running
south, and a rounded block behind the middle; the steps in front of the centre are added.

`along` runs east, with the front; `out` runs south, towards the plaza; (0, 0) is the pin, in the middle of the
centre block. The front of the side wings is at out 13.7, of the centre block at out 41.3, of the end wings at 68.8.
"""

OUTLINE = [
    (109.4721504, 36.6099923), (109.4722375, 36.6099924), (109.4722376, 36.6098991), (109.4722999, 36.6098991),
    (109.4723, 36.6097545), (109.4732432, 36.6097548), (109.4732436, 36.6090138), (109.4729187, 36.6090137),
    (109.4729184, 36.609509), (109.4723228, 36.6095087), (109.472323, 36.6092603), (109.4715845, 36.6092598),
    (109.4715842, 36.6095081), (109.4709973, 36.6095076), (109.470998, 36.6090123), (109.4706683, 36.609012),
    (109.4706672, 36.6097538), (109.4716173, 36.6097547), (109.4716171, 36.6099185), (109.4716791, 36.6099186),
    (109.471679, 36.6099979), (109.4717591, 36.609998), (109.4718512, 36.6100651), (109.4719599, 36.610092),
    (109.4720771, 36.610045), (109.4721504, 36.6099923),
]

# The rounded block behind the centre (OpenStreetMap's points, as along/out), north of the side wings' back at -13.7.
BACK = [(-30.2, -10.0), (-30.2, -32.0), (-24.7, -32.0), (-24.7, -40.8), (-17.5, -40.9), (-9.3, -48.3), (0.4, -51.3),
        (10.9, -46.1), (17.5, -40.2), (25.2, -40.2), (25.3, -29.8), (30.8, -29.8), (30.8, -10.0)]


def draw(h):
    s = h.site(90, 36.609631, 109.471955)
    part = h.part
    o = [[round(x, 7), round(y, 7)] for x, y in OUTLINE]
    p = []
    # The two end wings, running forward to the plaza.
    for a0, a1 in ((-115.1, -85.5), (86.1, 115.1)):
        p.append(part(s.box(a0, a1, -13.7, 68.8), 0, 19.0))
    # The long side wings: the body over a low arcade along its front, whose roof is the terrace at the hall's floor.
    for a0, a1 in ((-85.5, -33.1), (32.9, 86.1)):
        p.append(part(s.box(a0, a1, -13.7, 6.0), 0, 16.5))
        p.append(part(s.box(a0, a1, 6.0, 13.7), 0, 4.5))
    # The rounded block behind the centre.
    p.append(part(s.ring(BACK), 0, 16.5))
    # The centre block, with the seven arches, standing forward of the wings.
    p.append(part(s.box(-33.1, 32.9, -13.7, 41.3), 0, 25.0))
    # The steps up to the arches.
    p.append(part(s.box(-40.0, 40.0, 41.3, 50.0), 0, 1.5))
    p.append(part(s.box(-40.0, 40.0, 41.3, 45.5), 1.5, 3.0))
    mark = [
        '..#######..',
        '..#######..',
        '#.#######.#',
        '###########',
        '###.#.#.###',
        '###.#.#.###',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
