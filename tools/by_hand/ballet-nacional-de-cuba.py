"""Ballet Nacional de Cuba: the company's headquarters, Calzada 510 between D and E, Vedado, Havana. A one-storey house of
the "complex" type with an entrance hall (zaguan) and a central patio, built in 1889 and bought in 1943 by Laura Rayneri
(Pro Arte Musical) for the dance school of the neighbouring Teatro Auditorium, now the Amadeo Roldan; rehearsal halls
stand behind it on the same plot.

Sources: Prensa Latina and CubaPLUS on the open day of January 2025 (the address, 1889, the low house with zaguan and
central patio, the white and blue rehearsal halls; photographs of the light-blue entrance with its pilasters, iron
gates and stained-glass fanlight, and of the tiled patio with a cycad, one-storey wings with blue shutters and a
two-storey white wall behind); Cubanet, which places the seat next to the Amadeo Roldan; OpenStreetMap, whose way
361814555 ("Ballet Nacional de Cuba", arts centre, 2 levels, the pin's building) is the long hall at the back of the
plot, with ways 361814560/562/564/566 filling the same plot down to Calzada; and Esri aerial imagery, which lines up with
those outlines and shows a grey flat roof on the hall with a long raised rooflight down its middle, a red and an orange
tiled roof on the wing along the south-west side, a patio with a tree, and grey flat roofs on the house at the street.
The plot runs from Calzada back towards Calle 5, about 35 m wide, with the Amadeo Roldan to the south-west.
Published: the address, the date, the plan type, the uses. Estimated: every height (the house one storey with tall
Havana ceilings, about 7 m; the hall two storeys, 10 m), and which of the mapped back buildings belong to the house
(taken as the whole plot, from the shared plot lines). No photograph of the street front as a whole was found.
`along` runs north-east along Calzada (bearing 49.6) and `out` south-east towards it, both from the pin at the middle of
the hall; the house's street front is at out 72.
"""


def draw(h):
    s = h.site(49.6)
    part = h.part
    p = []
    # The rehearsal hall at the back of the plot (OpenStreetMap's "Ballet Nacional de Cuba"), flat, with its rooflight.
    p.append(part(s.box(-7.8, 7.8, -19.4, 19.4), 0, 10.0))
    p.append(part(s.box(-0.2, 2.8, -2.0, 12.0), 10.0, 11.2))
    # The wing along the south-west side: red roof at its back, orange tiled range towards the house, a low block.
    p.append(part(s.box(-27.8, -10.7, 12.1, 23.3), 0, 7.0, 1.5, 'hipped'))
    p.append(part(s.box(-19.8, -10.7, 23.3, 50.7), 0, 7.0, 2.0, 'gabled'))
    p.append(part(s.box(-26.9, -21.1, 24.7, 38.6), 0, 4.0))
    # Round the patio: the range behind it and a low gallery on its north-east side; the patio itself stays open.
    p.append(part(s.box(-8.0, 5.2, 21.2, 31.0), 0, 6.0))
    p.append(part(s.box(2.5, 5.2, 31.0, 49.9), 0, 4.5))
    # The 1889 house on Calzada: its flat-roofed main block, the side range along the Amadeo Roldan, the lower entrance side.
    p.append(part(s.box(-21.3, -7.5, 53.1, 71.9), 0, 7.0))
    p.append(part(s.box(-27.4, -21.3, 41.4, 70.3), 0, 6.5))
    p.append(part(s.box(-7.5, 6.2, 53.1, 71.9), 0, 5.5))
    # The ground the complex covers, from the mapped outlines.
    o = s.ring([(-7.8, -19.4), (7.8, -19.4), (7.8, 19.4), (5.2, 19.4), (5.2, 53.1), (6.3, 53.1), (6.3, 71.9),
                (-27.3, 71.9), (-27.4, 24.7), (-27.8, 12.1), (-7.8, 12.1)])
    # Its mark: the light-blue entrance, two pilasters under a cornice, the arch and its fanlight.
    mark = ['###########',
            '##.......##',
            '#..#####..#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '###.....###']
    # Seen from Calzada, looking north-west at the house with the hall behind it.
    return {'o': [o], 'p': p, 'v': 320, 'g': mark}
