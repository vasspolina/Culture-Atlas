"""Villa Esche, Parkstrasse 58, Chemnitz (Henry van de Velde, built 1902 to 1903 for Herbert Esche, extended 1911;
restored 1998 to 2001 by Werner Wendisch, partly with Karl-Heinz Barth; the Henry van de Velde Museum).

A cubic house of three storeys under a steep hipped roof of red tiles that stops in a flat top, on a slope that falls
east to the Parkstrasse. The side known from the street is the east front: a flat-roofed band of three storeys stands
in front of the house, its middle three bays rising to a segmental arched parapet over an arched loggia, a plain flat-
topped bay to the north of it, and to the south a balcony on posts over a veranda that curves round the south-east
corner. The other three sides are plain rendered fronts with the tiled roof above them.

Sources: OpenStreetMap way 66062584 (the outline, used as it is: it takes in the east band, the veranda and a terrace
on the south side); the Saxon state orthophoto (geodienste.sachsen.de, DOP 20 cm), which shows the hipped roof with its
flat top, the flat roof of the east band and a small flat-roofed block on the south side; photographs on Wikimedia
Commons (Category:Villa Esche: the east front from the street and the slope, "Villa Esche Chemnitz.JPG", "Villa Esche
01.jpg" and "Villa Esche Chemnitz 02, 03, 10"; the north-west side, "Chemnitz Villa Esche Rueckseite 2005.jpg"; the
south-west corner, "Villaesche.JPG"; the west terrace, "Chemnitz, die Villa Esche, Westseite.JPG").

No heights are published. Estimated from the photographs (three storeys over a socle, a tall ground floor): the eaves
of the house at 12.5 m and its flat roof top at 17.5 m; the east band at 13.5 m, its arched middle at 15.5 m at the
crown; the veranda deck at 4.2 m. Plan sizes from the orthophoto: the roof about 24 by 19 m with a flat top about
14 by 10 m, the east band 4 m deep and 13 m long. The small block on the south side (3.5 m) and the south terrace
(1 m) are read from the orthophoto only and are the least sure parts.

`along` runs north, `out` runs east, from the pin, which stands on the house.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    # OpenStreetMap's outline, in metres east (x) and north (y) of the pin, written as (along, out) = (y, x).
    outline = s.ring([(9.1, -14.6), (9.0, 14.7), (-13.1, 14.3), (-15.1, 13.3), (-15.7, 11.0), (-15.4, -7.9),
                      (-11.3, -7.9), (-11.3, -12.6), (-8.9, -14.7)])
    p = []
    # The house: three storeys to the eaves, the tiled roof sloping in to a flat top.
    p.append(part(s.box(-11.3, 8.6, -14.2, 10.4), 0, 12.5))
    p.append(part(s.box(-11.3, 8.6, -14.2, 10.4), 12.5, 17.5, 5.0, 'mansard'))
    # The east band: the plain north bay, and the arched middle (run back into the house so its curve faces east).
    p.append(part(s.box(3.5, 9.0, 10.4, 14.6), 0, 13.5))
    p.append(part(s.box(-5.0, 3.5, 4.0, 14.6), 0, 13.5))
    p.append(part(s.box(-5.0, 3.5, 4.0, 14.6), 13.5, 15.5, 2.0, 'round'))
    # The veranda round the south-east corner: its deck on posts, the room behind it under the deck.
    deck = s.ring([(-5.0, 10.4), (-5.0, 14.5), (-12.0, 14.4), (-13.6, 14.0), (-14.9, 13.2), (-15.6, 11.8),
                   (-15.6, 6.0), (-11.3, 6.0), (-11.3, 10.4)])
    p.append(part(deck, 3.6, 4.2))
    p.append(part(s.box(-11.3, -5.0, 10.4, 12.0), 0, 3.6))
    for a, o in ((-5.4, 14.0), (-10.0, 14.0), (-14.6, 12.8), (-15.2, 9.0), (-15.2, 6.4)):
        p.append(part(s.box(a - 0.15, a + 0.15, o - 0.15, o + 0.15), 0, 3.6))
    # The south side: a low terrace and the small flat-roofed block on it.
    p.append(part(s.box(-15.4, -11.3, -7.9, 2.7), 0, 1.0))
    p.append(part(s.box(-15.0, -11.3, -4.6, 2.7), 0, 3.5))
    return {
        'o': [outline],
        'p': p,
        'v': 270,
        'g': [
            '....#####..',
            '...#######.',
            '..#########',
            '.##########',
            '###########',
            '#.##.#.#.##',
            '###########',
            '#.##.#.#.##',
            '####...####',
            '####...####',
        ],
    }
