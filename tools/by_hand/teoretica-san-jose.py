"""TEOR/éTica, Calle 7 between Avenidas 9 and 11, No. 953, Barrio Amón, San José, Costa Rica (an old single-storey
town house of Barrio Amón, builder and date not found; the art space founded by Virginia Pérez-Ratton has used it
since 1999).

The record is an organisation, and it has a building of its own: the space says it is housed in an old house in
Barrio Amón, and OpenStreetMap maps that house as way 534139880 "TEORética" (building, 1 level, Avenida 11 No. 56)
on the south-west corner of Calle 7 and Avenida 11. Its study centre Lado V stands across Calle 7 to the east as a
separate two-storey building (way 534134160 "TEORéTica - Lado V") and is not drawn here.

Sources: the OpenStreetMap outline (an almost square block, 19 m along Calle 7 by 19 m along Avenida 11), which the
Esri World Imagery aerial matches: a pale low hipped roof covering the whole block, with a small light well in its
western half and a garden to the west. Photograph seen: teoretica.org "1503_TeMorf_Expo_Fachada_08", the Calle 7
front from the south-east: a white single-storey house on a rusticated plinth, tall doors and windows, a cornice and
a low-pitched corrugated metal roof that hips round the corner onto Avenida 11, with a deep eave there.
Published: one level (OpenStreetMap). Estimated from the photograph, by the doors (about 3 m with their transoms):
the walls 5 m to the eave, the roof rising about 2 m over the street range and less over the rear range.

Frame: h.site(10.7) at the house's south-east corner on Calle 7: `along` runs north up Calle 7 to Avenida 11,
`out` runs east, so the house lies at out -18.9 to 0, in metres.
"""

LAT, LON = 9.9381336, -84.0748642   # south-east corner of way 534139880
WALL = 5.0


def draw(h):
    s = h.site(10.7, LAT, LON)
    part = h.part
    ring = s.ring([(0, 0), (0.15, -18.9), (3.5, -18.8), (19.1, -18.55), (19.0, 0)])
    p = [
        part(ring, 0, WALL),                                              # the walls, one storey
        part(s.box(0, 19.0, -9.0, 0), WALL, WALL + 2.2, 2.2, 'hipped'),   # street range on Calle 7, hipped at the corner
        part(s.box(0.2, 19.0, -18.7, -9.0), WALL, WALL + 1.6, 1.6, 'hipped'),  # rear range towards the garden
    ]
    g = [
        '...........',
        '...........',
        '...........',
        '...#####...',
        '.#########.',
        '###########',
        '#.##.#.##.#',
        '#.##.#.##.#',
        '#.##.#.##.#',
        '###########',
    ]
    return {'o': [ring], 'p': p, 'v': 290, 'g': g}
