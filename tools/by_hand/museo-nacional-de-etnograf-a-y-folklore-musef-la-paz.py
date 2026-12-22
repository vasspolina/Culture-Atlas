"""Museo Nacional de Etnografia y Folklore (MUSEF), Calle Ingavi 916 at the corner of Calle Genaro Sanjines, La Paz:
the casona known as the Palacio (or Casa) de los Marqueses de Villaverde, built about 1730, a national monument since
1930, the museum's home since the 1960s.

A colonial town house of two storeys under low tiled roofs, its rooms set round courtyards; on the street corner an
enclosed wooden balcony (a mirador) wraps both fronts at the upper floor, and inside the main courtyard a carved stone
portal of mestizo baroque leads to the stair of honour. OpenStreetMap maps the house as a multipolygon (relation
9187314, building=public), with the main courtyard as its inner ring and an open yard cut into the back, and gives no
heights. The block beyond its south-east wall, the large white building and the glazed atrium seen behind the
courtyard in photographs, is mapped as the Tribunal Departamental de Justicia and is not drawn here.

Sources: the mapped outline, which agrees with the tiled roofs and the dark courtyard on Esri World Imagery (offset a
few metres north-east by parallax); Wikimedia Commons photographs "Esquina del MUSEF.jpg", "Fachada MUSEF La Paz.jpg",
"Musef (Lateral).jpg" (the two-storey street fronts and the corner balcony), "Musef3.JPG" and "Musef5.JPG" (the
courtyard, its arcades and the portal); Spanish Wikipedia for the date and the courtyards.
Published: the date and the plan (from the mapped outline: 25.6 m on Calle Ingavi, 35.2 m on Calle Genaro Sanjines,
the main courtyard about 10.5 by 7 m). Estimated from the photographs: the eaves at 8.5 m (a ground storey of about
4.5 m and an upper one of 4 m), tiled roofs 2 m high, the corner balcony from 4.8 to 8 m (its roof to 8.4 m) standing out 0.9 m from both
fronts, and the low glazed hall between the main courtyard and the back yard (ribbed glazing on the imagery) at 7 m.

`along` runs south-east down Calle Ingavi from the street corner (bearing 122); `out` runs south-west down Calle Genaro
Sanjines, into the block. The origin is the street corner; the pin stands in the main courtyard.
"""

EAVE = 8.5
ROOF = 2.0


def draw(h):
    s = h.site(122, -16.4942867, -68.1351557)
    part = h.part
    outline = s.ring([(0, 0), (25.6, 0), (25.7, 35.2), (18.8, 35.3), (18.7, 25.1), (8.4, 25.1), (8.5, 35.3),
                      (0.1, 35.2)])
    p = []
    # The front on Calle Ingavi, the whole width of the house.
    p.append(part(s.box(0, 25.6, 0, 8.4), 0, EAVE + ROOF, ROOF, 'hipped'))
    # The wing on Calle Genaro Sanjines, to the back of the lot.
    p.append(part(s.box(0, 7.4, 8.4, 35.2), 0, EAVE + ROOF, ROOF, 'hipped'))
    # The south-east wing, against the court house next door, to the back.
    p.append(part(s.box(17.9, 25.7, 8.4, 35.3), 0, EAVE + ROOF, ROOF, 'hipped'))
    # The low hall between the main courtyard and the back yard, under a glazed ridge.
    p.append(part(s.box(7.4, 17.9, 15.6, 25.1), 0, 7.0, 1.0, 'gabled'))
    # The enclosed wooden balcony round the street corner at the upper floor.
    p.append(part(s.ring([(-0.9, -0.9), (4.8, -0.9), (4.8, 0), (0, 0), (0, 4.0), (-0.9, 4.0)]), 4.8, 8.0))
    # Its own tiled roof, under the eaves of the house.
    p.append(part(s.ring([(-1.1, -1.1), (5.0, -1.1), (5.0, 0), (0, 0), (0, 4.2), (-1.1, 4.2)]), 8.0, 8.4))
    return {
        'o': [outline],
        'p': p,
        'v': 170,
        'g': [
            "...........",
            "...#######.",
            "..#########",
            ".##########",
            "#####.....#",
            "#.#.#.#.#.#",
            "#####.....#",
            "..#.......#",
            "..#.##.##.#",
            "..#.##.##.#",
            "###########",
        ],
    }
