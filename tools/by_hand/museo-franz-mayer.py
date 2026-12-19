"""Museo Franz Mayer, Avenida Hidalgo 45, Mexico City: the former Hospital de San Juan de Dios (hospital of the order from
1604, rebuilt in the 17th and 18th centuries; restored 1981 to 1986 and opened as the museum on 15 July 1986).

OpenStreetMap outlines the hospital well (relation 8546501, "Museo Franz Mayer", two levels, no height): a block of about
91 by 48 m on the north side of the Plaza de la Santa Veracruz, with the Claustro Mayor as its one open court, and the
Templo de San Juan de Dios built against its south-west side. The outline is kept as mapped; the church is not part of
the museum and is left out. Heights come from the photographs on Wikimedia Commons ("Ex Hospital de San Juan de Dios o
Ex Hospital de la Mujer 01.jpg", "Museo Franz Meyer & Temple of San Juan de Dios - Mexico 2024.jpg",
"FranzMayerMuseumMexicoCity.JPG", all from the plaza) and from Esri satellite imagery; none is published, all are
estimates: the red two-storey front with its flat roof and stone cornice, about 11.5 m against the people at its door;
the bay over the entrance, beside the church, a little higher (13.5 m) under its sloping parapet; behind the front range
a square roof that stands about 2 m above the rest (its shadow on the imagery), drawn at 13.5 m; the cloister wings and
the north ranges at 11 m. The retractable canvas roof the INAH approved over the cloister in 2024 is a light awning and
is not drawn: the court stays open, as the imagery shows it with its four trees.
`along` runs east-south-east along the front, from behind the church towards the Museo Nacional de la Estampa; `out`
runs south, towards the plaza and Avenida Hidalgo. The front faces the plaza at out = 26.7 from along = -3.4 to 32.1;
the cloister lies between along = -44.7 and -22.5, out = 7.3 and 25.9.
"""


def draw(h):
    s = h.site(102.5, 19.43731, -99.14318)
    part = h.part
    p = []
    # The front range on the plaza, two storeys under a flat roof.
    p.append(part(s.box(-3.4, 32.1, 20.5, 26.7), 0, 11.5))
    # The entrance bay in the corner by the church, higher, its door set forward of the front.
    p.append(part(s.ring([(-6.9, 20.5), (2.0, 20.5), (2.0, 26.7), (-3.4, 26.7), (-3.4, 30.7), (-5.8, 30.7), (-6.9, 31.7)]), 0, 13.5))
    # The raised square roof behind the front range.
    p.append(part(s.box(-1.5, 21.5, -6.0, 20.5), 0, 13.5))
    # The east range down the side and the north range behind the square.
    p.append(part(s.ring([(21.5, -17.1), (33.3, -17.1), (32.1, 20.5), (21.5, 20.5)]), 0, 11.0))
    p.append(part(s.box(-3.4, 21.5, -17.3, -6.0), 0, 11.0))
    # Between the cloister and the square: the range of small light wells, behind the church's nave at its south end.
    p.append(part(s.ring([(-22.5, -17.4), (-3.4, -17.3), (-3.4, -6.0), (-1.5, -6.0), (-1.5, 20.5), (-6.9, 20.5), (-6.9, 31.7), (-22.5, 31.7)]), 0, 11.0))
    # The four wings round the Claustro Mayor.
    p.append(part(s.box(-58.9, -22.5, -17.6, 7.3), 0, 11.0))
    p.append(part(s.ring([(-58.6, 25.9), (-22.5, 25.9), (-22.5, 31.7), (-26.4, 31.7), (-26.4, 30.2), (-58.1, 30.1)]), 0, 11.0))
    p.append(part(s.ring([(-58.9, 7.3), (-44.7, 7.3), (-44.7, 25.9), (-58.6, 25.9)]), 0, 11.0))
    # The ground it covers, as OpenStreetMap outlines it, with the cloister open.
    outer = s.ring([(-58.1, 30.1), (-47.0, 30.1), (-37.3, 30.2), (-26.4, 30.2), (-26.4, 31.7), (-6.9, 31.7), (-6.5, 31.1),
                    (-5.8, 30.7), (-3.4, 30.7), (-3.5, 28.7), (-3.4, 26.7), (13.9, 26.7), (32.1, 26.8), (33.3, -17.1),
                    (-4.1, -17.3), (-12.9, -17.4), (-21.4, -17.4), (-58.9, -17.6)])
    court = s.ring([(-22.6, 25.9), (-22.5, 7.4), (-44.6, 7.2), (-44.8, 25.8)])
    # Its mark: the front from the plaza, the higher bay with the door at the left, two rows of windows.
    mark = ['###........',
            '####.......',
            '###########',
            '#.##.#.#.##',
            '#.##.#.#.##',
            '###########',
            '###########',
            '#.##.#.#.##',
            '#.##.#.#.##',
            '#.#########']
    # Seen from the plaza: the camera looks north-north-east at the front.
    return {'o': [outer, court], 'p': p, 'v': 12, 'g': mark}
