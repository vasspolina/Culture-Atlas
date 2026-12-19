"""American Folk Art Museum, 2 Lincoln Square, New York: a ground-floor tenant, so the whole building it stands in is drawn,
2 Lincoln Square (also 60 West 66th Street and 125 Columbus Avenue), the block front on Columbus Avenue from 65th to
66th Street, opposite Lincoln Center. Built 1975 for the Church of Jesus Christ of Latter-day Saints, which owns it:
- the church block (the 1975 stake center, since 2004 the Manhattan New York Temple on its upper floors): six storeys
  in white stone, fronting Columbus Avenue and 65th Street, its ground floor set back behind piers on Columbus Avenue;
  at the 65th Street corner a stepped stone tower with a slender spire and the gilt statue of the angel Moroni (2004);
- the residential tower: a plain slab of 36 storeys, brick with light bays, on the 66th Street corner behind the church
  block, its long faces to 65th and 66th Streets. The museum's shopfront is in the ground floor on Columbus Avenue.
The temple closed on 2 March 2024 for an interior renovation of about three years (OpenStreetMap tags the church block
"construction"); the building stands and keeps its shape, so it is drawn.

Sources: OpenStreetMap's outlines (the church block, way 160143935, "Manhattan New York Temple", 26 m; the tower,
way 162776007, "2 Lincoln Square", and its parts 316372350, 102.1 m and 36 levels, 316372348, a roof bulkhead to
110 m, and 316372349, a 10 m strip); Wikimedia Commons photographs "Mormon Temple Lincoln Square.jpg" (the corner of
Columbus Avenue and 65th Street from the southwest, the tower behind; the museum's red sign shows at the north end of
the ground floor) and "American Folk Art Museum (48047410506).jpg" (the shopfront in the stone ground floor); the
Wikipedia article on the temple; the Skyscraper Center (36 floors, 111.6 m). Published: 36 storeys, 111.6 m overall
(taken as the top of the bulkhead), the church block's six storeys, the statue's 10 ft (3 m). Kept from OpenStreetMap:
the outlines, the church block at 26 m, the tower roof at 102.1 m. Estimated from the photograph: the ground floor's
set-back (2.5 m on Columbus Avenue, 2 m on 65th Street, under a 5 m soffit) and its piers; the stepped tower, about
7 by 6 m, to 31 m and then 36 m; the spire to about 41 m and the statue to 44 m (the temple's listed height, 120 ft or
37 m, reads lower than the photograph shows, so it is taken as the stepped tower's top).

`along` runs up Columbus Avenue (Manhattan north, bearing 29) from the pin; `out` runs east, away from the avenue. The
Columbus Avenue front is at out = -3, 65th Street at along = -33, 66th Street at along = 25.7; the tower fills
along = 6.4 to 25.7, out = 1.8 to 42.8.
"""

LAT, LON = 40.77323, -73.981596

TEMPLE = [(-73.9814949, 40.7728554), (-73.9815989, 40.7729002), (-73.9816042, 40.7728931), (-73.9818171, 40.7729837),
          (-73.981624, 40.7732442), (-73.981575, 40.7733104), (-73.9815312, 40.7733695), (-73.9814829, 40.7733495),
          (-73.9815396, 40.7732728), (-73.9812711, 40.7731589), (-73.981281, 40.7731455), (-73.9813418, 40.7730614)]
OUTLINE = [(-73.9814949, 40.7728554), (-73.9815989, 40.7729002), (-73.9816042, 40.7728931), (-73.9818171, 40.7729837),
           (-73.981624, 40.7732442), (-73.981575, 40.7733104), (-73.9815312, 40.7733695), (-73.9814829, 40.7733495),
           (-73.9814279, 40.7734238), (-73.9810046, 40.7732443), (-73.9811163, 40.7730933), (-73.9811262, 40.7730799),
           (-73.981281, 40.7731455), (-73.9813418, 40.7730614)]


def draw(h):
    s = h.site(29, LAT, LON)
    part = h.part
    p = []
    ring = lambda pts: [list(q) for q in pts] + [list(pts[0])]
    # The church block: the ground floor behind piers, then the six storeys of white stone over the whole lot.
    p.append(part(s.ring([(-31, 27.7), (-31, -0.5), (16.2, -0.5), (16.3, 1.9), (6.5, 1.8), (6.4, 27.8)]), 0, 5.0))
    p.append(part(ring(TEMPLE), 5.0, 26.0))
    for a in (-32.0, -25.5, -19.0, -12.5, -6.0, 0.5, 7.0, 13.5):
        p.append(part(s.box(a, a + 1.1, -2.6, -1.5), 0, 5.0))
    # The stepped corner tower over 65th Street and Columbus Avenue, the spire and the statue.
    p.append(part(s.box(-31.5, -24.5, -1.0, 5.0), 26.0, 31.0))
    p.append(part(s.box(-30.5, -25.5, 0.0, 4.0), 31.0, 36.0))
    p.append(part(s.box(-28.4, -27.6, -1.4, -0.6), 26.0, 41.0))
    p.append(part(s.circle(-28.0, -1.0, 0.5, 8), 41.0, 44.0, 3.0, 'cone'))
    # The residential tower on the 66th Street corner, its roof bulkhead, and the low strip on its south side.
    p.append(part(s.box(6.4, 25.7, 1.8, 42.8), 0, 102.1))
    p.append(part(s.box(12.9, 20.4, 12.2, 20.3), 102.1, 111.6))
    p.append(part(s.box(4.6, 6.4, 27.8, 42.7), 0, 10.0))
    mark = ['##.........',
            '##.........',
            '##.....#...',
            '##.....#...',
            '##....###..',
            '##....###..',
            '###########',
            '###########',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the corner of Columbus Avenue and 65th Street, as in the photograph: the camera looks northeast.
    return {'o': [ring(OUTLINE)], 'p': p, 'v': 70, 'g': mark}
