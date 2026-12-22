"""Marres, House for Contemporary Culture, Capucijnenstraat 98, Maastricht (a town house of about 1680-1700, built for
mayor Henricus Thisius van Ingenop; named after the Marres brewing family who lived there until 1964; opened to the
public by Marres in 1998-99). Marres has the whole house, its gatehouse and the garden behind, so it is drawn.

The building is one BAG object (pand 0935100000016823, OpenStreetMap way 276240029, original build year 1700 in
3D BAG): along the street, from north-west to south-east, the white five-bay house with grey Namur-stone window
frames and the carved door, a grey three-bay house, and the narrow white gatehouse whose round-arched gate leads to
the garden and Marres Kitchen. Sources: Wikimedia Commons photographs "Maastricht-Statenkwartier, Capucijnenstraat,
Marres01.JPG" (the white house, square on) and "...Marres02.JPG" (gatehouse, grey house and white house, looking
north-west up the street); the Marres website (history); and the 3D BAG LoD2.2 model of the pand (heights from
AHN laser altimetry), which gives every roof plane used here.

From 3D BAG (measured, rounded to 0.1 m, above ground at 47.9 m NAP): white house eaves 11.0-11.4 m, ridge 15.7 m,
ridge running with the street; grey house eaves 10.8 m, ridge 14.6 m, also with the street; gatehouse eaves 8.8 m,
ridge 11.6 m; rear wing behind the white house ridge about 9.0 m, falling to about 5 m at the back and low toward the
house, with a small flat roof at 7.2 m; one-storey rear part behind the grey house flat at 3.7 m. Footprint is the
OpenStreetMap (BAG) outline: street front 24.3 m, depth about 21 m. Simplified: the rear wing's slopes are drawn as one
gabled roof, its hipped end left out; dormers on the white house are left out.
`along` runs down Capucijnenstraat toward the south-east (bearing 150) from the pin; `out` runs back from the street
into the block (south-west); the street front is at out -4.3.
"""


def draw(h):
    s = h.site(150)
    part = h.part

    def ridge_along(q):           # gabled roof whose ridge runs with the street although the part is deeper than wide
        q[6] = 1
        return q

    F = -4.3                      # the street front
    p = [
        # The white five-bay house: three storeys under a pitched roof, ridge along the street.
        part(s.box(-2.8, 10.3, F, 3.4), 0, 15.7, 4.6, 'gabled'),
        # The grey three-bay house, slightly lower.
        ridge_along(part(s.box(10.3, 17.3, F, 2.9), 0, 14.6, 3.8, 'gabled')),
        # The gatehouse with the arch to the garden.
        ridge_along(part(s.box(17.3, 21.5, F, 3.1), 0, 11.6, 2.8, 'gabled')),
        # The rear wing behind the white house, and its small flat roof.
        part(s.box(-2.8, 10.4, 3.4, 16.6), 0, 9.0, 4.0, 'gabled'),
        part(s.box(-0.2, 5.7, 3.2, 6.0), 0, 7.2),
        # The one-storey rear part behind the grey house.
        part(s.ring([(10.4, 2.9), (17.3, 2.9), (17.3, 5.4), (17.5, 5.4), (17.3, 15.9), (10.4, 15.9)]), 0, 3.7),
    ]
    o = [[[5.68605, 50.8517443], [5.6859537, 50.8517107], [5.6859214, 50.8517449], [5.6858951, 50.8517348],
          [5.6858982, 50.8517312], [5.6857665, 50.8516853], [5.6857226, 50.8517388], [5.6857106, 50.8517347],
          [5.6856179, 50.8518396], [5.6857518, 50.8518889], [5.6858774, 50.8519331], [5.68605, 50.8517443]]]
    return {
        'o': o,
        'p': p,
        'v': 240,                 # the street front faces east-north-east: the camera looks west-south-west at it
        'g': [
            '...........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '###########',
        ],
    }
