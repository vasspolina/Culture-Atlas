"""Russia, My History historical park, Moscow: Pavilion No. 57 at VDNKh, on Industry Square.

Built 1966-67 as the Consumer Goods pavilion (architects I. Vinogradsky, V. Zaltsman, V. Doktorovich), later the
Pavilion of Intersectoral Thematic Exhibitions No. 1; rebuilt in 2015, when a mezzanine was added inside, and opened as
the historical park on 29 December 2015. Outside it is one long flat-roofed box: a glass curtain wall over the lower
three quarters of the long south-west front, a band of dark metal cladding above it, flat roof with plant on it.

Sources: OpenStreetMap relation 14523199 (named "Pavilion No. 57 Russia - My History", height 16 m), vdnh.ru (architects,
date, 2015 rebuilding), photographs of the south-west front (vdnh.ru; Commons, G. Grachev 2016 and "Pavilion 57 01"),
Esri World Imagery at zoom 19 for the roof. The mapped outline matches the aerial view (229 by 58.4 m) and is used as it
is. Published: height 16 m (OSM). Estimated: the rooftop plant (small housings about 4 m square, 1.5 m high, and three
larger units), placed from the aerial view.

The record's pin lies about 265 m north-east of the pavilion; the frame is set on the pavilion's west corner.
`along` runs from the west corner south-east along the south-west front (bearing 136.9); `out` runs square to it, so the
front is out = 0 and the north-east side is out = -58.4. The camera looks north-east at the glazed front.
"""

RING = [
    [37.6256925, 55.8349660], [37.6257211, 55.8349488], [37.6257491, 55.8349318], [37.6258149, 55.8348921],
    [37.6258427, 55.8348752], [37.6258696, 55.8348590], [37.6273777, 55.8339473], [37.6273996, 55.8339340],
    [37.6274212, 55.8339209], [37.6278801, 55.8336435], [37.6276834, 55.8335409], [37.6276818, 55.8335401],
    [37.6276171, 55.8335063], [37.6273882, 55.8333869], [37.6273272, 55.8333550], [37.6273254, 55.8333541],
    [37.6271953, 55.8332863], [37.6268977, 55.8334661], [37.6268566, 55.8334910], [37.6268137, 55.8335170],
    [37.6265076, 55.8337020], [37.6262510, 55.8338571], [37.6259879, 55.8340162], [37.6256723, 55.8342070],
    [37.6256401, 55.8342264], [37.6256082, 55.8342457], [37.6250619, 55.8345760], [37.6250300, 55.8345953],
    [37.6249997, 55.8346136], [37.6247038, 55.8347925], [37.6253887, 55.8351497],
]

# rooftop housings seen from above: (along, out)
SMALL = [(22.6, -42.0), (22.1, -13.7), (54.6, -41.8), (54.4, -13.4), (87.6, -42.0), (87.6, -13.3),
         (108.0, -22.8), (131.4, -33.1), (131.2, -20.7), (210.4, -12.0), (210.1, -39.9)]
LARGE = [(102.5, -45.2, 11, 9), (174.9, -45.2, 10, 8), (182.6, -10.5, 12, 6)]


def draw(h):
    s = h.site(136.9, 55.8347925, 37.6247038)
    ring = RING + [RING[0]]
    parts = [h.part(ring, 0, 16)]
    for a, o in SMALL:
        parts.append(h.part(s.box(a - 2, a + 2, o - 2, o + 2), 16, 17.5))
    for a, o, la, lo in LARGE:
        parts.append(h.part(s.box(a - la / 2, a + la / 2, o - lo / 2, o + lo / 2), 16, 18))
    return {
        'o': [ring],
        'p': parts,
        'v': 47,
        'g': [
            '...........',
            '...........',
            '...........',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '...........',
        ],
    }

