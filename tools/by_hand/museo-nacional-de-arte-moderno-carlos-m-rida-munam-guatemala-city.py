"""Museo Nacional de Arte Moderno Carlos Merida (MUNAM), Guatemala City: Salon 6 of the Finca La Aurora, zone 13.

A single-storey exhibition hall built by the architect Roberto Moreno and opened in 1939, one of the fair halls of the
Ubico years; the modern-art museum moved in on 16 October 1975. One great hall under a flat coffered mahogany ceiling,
lit by a row of round-headed windows high in its long walls (the sources count 52), and on the west long side a porch
of three round arches on Tuscan columns under a curved, scrolled gable with finials, reached by a flight of steps.

Sources: OpenStreetMap way 406986472 ("Museo de Arte Moderno 'Carlos Merida'"), whose outline is kept: a hall about
55 by 31 m, its long axis at bearing 15, with a porch 15 m wide and 4 m deep in the middle of the west side; Esri
aerial imagery (a pale pitched roof over the whole hall); photographs of the porch front and of the hall inside
(Agencia Guatemalteca de Noticias 2023, Latina Republic 2022); the Ministry of Culture page (architect, date) and a
Waymarking entry (52 windows). Published: architect, date, window count. Estimated from the photographs, scaled by
the porch columns at about 4.5 m: hall walls with parapet 10.5 m, a low roof to 12.5 m, porch 9 m to its cornice, the
gable crest 13.5 m and its finial 15.5 m. The east (back) side was not seen and is drawn plain.

Frame: origin at the hall's south-west corner; `along` runs north-north-east up the west front (bearing 15), `out`
runs east into the hall, so the porch stands at negative `out`. The record's pin (14.59, -90.529) is rounded and
falls by the airport, about 830 m south; the building is drawn where it stands.
"""

LAT, LON = 14.5972273, -90.5291335


def draw(h):
    s = h.site(15, LAT, LON)
    P = h.part
    o = [[[-90.5289913, 14.5977034], [-90.5287173, 14.5976303], [-90.5288534, 14.5971526],
          [-90.5291335, 14.5972273], [-90.5290831, 14.597404], [-90.5291176, 14.5974132],
          [-90.5290805, 14.5975435], [-90.5290399, 14.5975327], [-90.5289913, 14.5977034]]]
    hall = s.ring([(0, 0), (55.2, 0), (55.3, 31.0), (0, 31.2)])
    p = [
        P(hall, 0, 10.5),                                   # the hall's walls and parapet
        P(s.box(1.2, 54.0, 1.2, 29.8), 10.5, 12.5, 2.0, 'hipped'),   # its pale pitched roof
        P(s.box(17.5, 38.8, 0, 2.5), 10.5, 12.0),           # raised frontispiece behind the porch (oculus bays)
        P(s.box(20.6, 35.7, -3.9, 0), 0.8, 9.0),            # porch of three arches
        P(s.box(22.0, 34.3, -3.9, -0.6), 9.0, 11.5),        # curved gable, lower step
        P(s.box(25.0, 31.3, -3.9, -1.0), 11.5, 13.5, 1.5, 'round'),  # gable crest
        P(s.circle(28.15, -2.6, 0.6, 12), 13.5, 15.5, 1.4, 'cone'),  # crest finial
        P(s.box(19.2, 37.1, -6.3, 0), 0, 0.8),              # flight of steps
    ]
    for a in (21.1, 35.2):                                   # finials on the porch's corner piers
        p.append(P(s.circle(a, -3.4, 0.45, 10), 9.0, 11.0, 1.2, 'cone'))
    for a in (18.0, 38.3):                                   # finials on the frontispiece ends
        p.append(P(s.circle(a, 0.8, 0.45, 10), 12.0, 13.8, 1.2, 'cone'))
    g = [
        '.....#.....',
        '....###....',
        '..#######..',
        '.#########.',
        '###########',
        '#..#...#..#',
        '#..#...#..#',
        '#.##...##.#',
        '#.##...##.#',
        '###########',
    ]
    return {'o': o, 'p': p, 'v': 105, 'g': g}
