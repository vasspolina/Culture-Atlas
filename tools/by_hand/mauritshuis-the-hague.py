"""Mauritshuis, The Hague (Jacob van Campen with Pieter Post, built 1636 to 1641 for Johan Maurits van Nassau-Siegen;
its cupola burnt in 1704 and was not rebuilt; renovated and extended by Hans van Heeswijk, 2012 to 2014).

The house is a free-standing, almost square Dutch-classicist block on the south bank of the Hofvijver: a raised
basement, two tall storeys under giant pilasters, four stone fronts and a steep hipped roof with two chimneys. A
triangular pediment crowns the middle bays of the front on the pond and of the entrance front on the Plein side
(Korte Vijverberg). The 2014 extension put the entrance in an underground foyer under the forecourt and the
Korte Vijverberg, which leads up into the Royal Dutch Shell Wing: the brick Art Deco corner building of Sociëteit
De Witte (J. Limburg, about 1930) across the street at Plein 29. Because that foyer ties it to the museum, the
wing is drawn too; the foyer itself is underground and not drawn, nor is the rest of the De Witte club.

Sources: the OpenStreetMap outlines of "Mauritshuis" (way 58616683, 26.2 by 24.4 m) and "Mauritshuis, the Royal Dutch
Shell wing" (way 289066419, Plein 29, with its rounded corner), both used as mapped; Wikipedia (two storeys,
symmetrical, cupola lost 1704); the museum's history page and Architectural Record (the underground foyer and the
link to the Art Deco wing). No heights are published: the eaves at 14.5 m, the roof 6.5 m high (ridge 21 m), the
pediments 3 m and the chimneys to 22.5 m are estimated from the proportions of the familiar view across the
Hofvijver (the front about 26 m wide, its eaves a little over half that); the Shell wing at 14 m with a flat roof
is an estimate.

`along` runs east-north-east (bearing 61) along the front on the Hofvijver, from the house's north-west corner;
`out` runs south-south-east, away from the pond, so the pond front is out = 0 and the Plein-side front along = 26.2.
The camera looks south-south-east across the water (v = 151). The pin stands inside the house.
"""


def draw(h):
    s = h.site(61, 52.0804397, 4.3140446)    # the house's north-west corner
    P = h.part
    L, W = 26.2, 24.4
    EAVES, ROOF = 14.5, 6.5
    house = s.box(0, L, 0, W)
    p = [
        P(house, 0, EAVES),
        P(house, EAVES, EAVES + ROOF, ROOF, 'hipped'),
        # pediment on the pond front: middle three bays, ridge running back into the roof
        P(s.box(9.6, 16.6, 0, 8), EAVES, EAVES + 3, 3, 'gabled'),
        # pediment on the entrance front (Plein side)
        P(s.box(17.2, L, 8.7, 15.7), EAVES, EAVES + 3, 3, 'gabled'),
        # two chimneys
        P(s.box(5.6, 7.0, 11.4, 13.0), EAVES, 22.5),
        P(s.box(19.2, 20.6, 11.4, 13.0), EAVES, 22.5),
    ]
    wing = [[4.314847, 52.080485], [4.3146805, 52.0804281], [4.3146965, 52.0804116], [4.3147579, 52.0803458],
            [4.3147956, 52.0803021], [4.3148371, 52.0802784], [4.3148531, 52.0802661], [4.3148704, 52.0802592],
            [4.3148901, 52.0802555], [4.3149108, 52.0802553], [4.3149307, 52.0802587], [4.3149474, 52.0802624],
            [4.3150293, 52.0802767], [4.314847, 52.080485]]
    p.append(P(wing, 0, 14))
    mark = [
        '.....#.....',
        '....###....',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [house, wing], 'p': p, 'v': 151, 'g': mark}
