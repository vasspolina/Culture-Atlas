"""National Museum of Nepal, Chhauni, Kathmandu (opened 1928 as the Arsenal Museum, public since 1938).

Three gallery buildings in one garden. The Historical Museum is a white three-storey square round a small court under
red hipped roofs (a barracks and arsenal of Bhimsen Thapa's time, about 1819), its front to the east-south-east behind
the gate. The Juddha art gallery (1943) is a white two-storey square with a flat roof and a stepped tower at its
middle. The Buddhist Art Gallery (1995) is a low red hall under a two-tier hipped roof with a gabled porch.

Sources: Esri's aerial (zoom 19) for all three plans; OpenStreetMap maps the historical building as a ring with its
court (relation 12278961, within 5 m of the aerial) and the art gallery's tower (way 1396494635), and names the
grounds Chhauni Museum (way 136488251). Photographs: the historical building over its gate (en.wikipedia.org,
wondersofnepal.com), the art gallery from its path and from a corner (holidify.com, nepal-travel-guide.com), the
Buddhist gallery across its round lawn (dreamstime.com, kathmandupost.com).
Heights: none published. Counted in the photographs: historical building three storeys (11 m to the eaves, the middle
bay one storey more), art gallery two tall storeys (10 m) with a tower of three steps (to about 20), Buddhist gallery
one storey (eaves 4 m, upper roof about 11). The gate and its two small lodges are left out.

`along` runs east-south-east (bearing 111) from a point in the garden, 27.705375, 85.289203; `out` runs
south-south-west.
"""


def draw(h):
    s = h.site(111, 27.705375, 85.289203)
    B = lambda a0, a1, o0, o1, b, t, r=0, sh='': h.part(s.box(a0, a1, o0, o1), b, t, r, sh)
    hist = [(-67.5, -27.5), (-34, -27.5), (-34, 8), (-67.5, 8)]
    court = [(-56, -16), (-46, -16), (-46, -4), (-56, -4)]
    art = s.box(30, 57, -25.5, 1)
    bud = s.box(5, 29.5, 27, 51)
    p = [  # Historical Museum: four ranges round the court
        B(-45.5, -34, -27.5, 8, 0, 14, 3, 'hipped'),
        B(-67.5, -56, -27.5, 8, 0, 14, 3, 'hipped'),
        B(-67.5, -34, -27.5, -16, 0, 14, 3, 'hipped'),
        B(-67.5, -34, -4, 8, 0, 14, 3, 'hipped'),
        B(-41, -33, -14.5, -5, 0, 15, 2, "hipped"),          # the higher middle bay of the front
        # Juddha art gallery
        h.part(art, 0, 10),
        B(37, 50, -18.7, -5.7, 10, 13.5),
        B(39, 48, -16.7, -7.7, 13.5, 16.5),
        B(41, 46, -14.7, -9.7, 16.5, 20, 1.5, 'pyramidal'),
        # Buddhist Art Gallery
        h.part(bud, 0, 6.5, 2.5, 'hipped'),
        B(10, 24.5, 32, 46, 6.5, 11, 3, 'hipped'),
        B(29.5, 33, 35, 43, 0, 8, 2.5, 'gabled')]
    return {'o': [s.ring(hist), s.ring(court), art, bud], 'p': p, 'v': 291, 'g': [
        '...#####...',
        '..#######..',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '#####.#####']}
