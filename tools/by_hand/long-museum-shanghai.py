"""Long Museum Pudong (龙美术馆 浦东馆), No. 210, Lane 2255, Luoshan Road, Pudong, Shanghai (conversion by Zhong Song,
opened 18 December 2012).

The record's pin stands on the Pudong branch, not on the West Bund branch (Atelier Deshaus, 2014, by the Xuhui
riverside about 12 km to the south-west), so the Pudong building is drawn. It is a former commercial building of the
Tomson villa estate, refitted as a museum: a closed box of pale granite. At its south-east corner the ground floor is
open under the box, along the whole east front and part of the south one, with square pillars at the edge.

Sources: OpenStreetMap way 506740637 "龙美术馆（浦东馆）" (wikidata Q18712414), a four-cornered outline of about
62 by 54 m; the Esri World Imagery aerial (zoom 19), with a glass roof of about 30 m square and a lower block at the
north-east corner, its roof about half as high; two photographs of the south-east corner, one on the museum's own page
(thelongmuseum.org/pudong.html), one on huajia.cc. Published: basement plus three floors, granite cladding.
Worked out from the corner photograph's perspective, with the east front at 38 m: the box about 16 m high, its
underside at 3.7 m, the opening about 25 m along the south front, the pillars about 8.5 m apart. Estimated: the depth of
the open ground floor (7 m), the lower block's height (8 m) and the glass roof's rise (1.2 m). Plant is left out.

Frame: h.site(79.1) at the outline's north-west corner: `along` runs east-north-east along the north side, `out` runs
south-south-east, square to it, in metres.
"""

NW = (31.2183136, 121.5693507)
# OpenStreetMap way 506740637, [lon, lat], north-west corner first.
RING = [[121.5693507, 31.2183136], [121.5699849, 31.2184179], [121.5700926, 31.2179468],
        [121.5694544, 31.2178338], [121.5693507, 31.2183136]]
TOP, UNDER = 16.0, 3.7


def draw(h):
    s = h.site(79.1, *NW)
    part = h.part
    A, O, n, lo = 62.0, 53.8, 17.0, 53.5        # east and south walls; the lower block's south and west edges
    b = s.ring([(0, 0), (lo, 0), (lo, n), (A, n), (A, O), (0, O)])
    p = [
        part(b, UNDER, TOP),
        # The ground floor, drawn in at the south-east corner.
        part(s.ring([(0, 0), (lo, 0), (lo, n), (A - 7, n), (A - 7, O - 7), (A - 25, O - 7), (A - 25, O), (0, O)]), 0, UNDER),
        # The lower block at the north-east corner.
        part(s.box(lo, A, 0, n), 0, 8.0),
        # The glass roof over the central hall, measured off the aerial.
        part(s.box(13, 45, 19, 50), TOP, TOP + 1.2),
    ]
    # The pillars along the east front.
    for k in range(4):
        x = O - 3.5 - 8.5 * k
        p.append(part(s.box(A - 1.5, A - .5, x - .5, x + .5), 0, UNDER))
    # Its mark: a closed box with one small window, lifted off the ground at the corner.
    mark = ['...........',
            '###########',
            '###########',
            '#######..##',
            '###########',
            '###########',
            '###########',
            '####.......',
            '####.#.#.#.',
            '####.#.#.#.']
    # Seen from the road junction to the south-east, at the corner.
    return {'o': [RING], 'p': p, 'v': 305, 'g': mark}
