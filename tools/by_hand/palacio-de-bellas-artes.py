"""Palacio de Bellas Artes, Mexico City (Adamo Boari, 1904-1913; finished by Federico Mariscal, 1932-1934).

From photographs on Wikimedia Commons: the south front from the Alameda end of Avenida Juárez ("Bellas Artes 01.jpg"),
the front from the roof of La Nacional, the dome with its western side dome ("Palacio de Bellas Artes y Torre
Latinoamericana.jpg"), the dome from the Torre Latinoamericana (in "Alameda Central desde el aire 1.jpg"), and two
Compañía Mexicana Aerofoto views of about 1934 from the north ("TOMAS ÁEREAS BELLAS ARTES"), which show the stage
tower, the ribbed vault over the hall and the side domes. Published (Spanish Wikipedia): 53 m to the top of the eagle
group, 42.5 m to the roof, taken here as the crown of the main dome. Estimated from the photographs, scaled by the
58 m width of the front: the front's cornice and balustrade at 22.5 m, the corner pavilions at 25 m, the arched centre
bay at 29.5 m, the dome's base at 37 m and its width at about 23 m, the side domes to 33.5 m. The stage tower (37 m)
and the hall vault (33 m) keep OpenStreetMap's heights; the outline is OpenStreetMap's, which fits the photographs.
The main front faces south onto Avenida Juárez: `along` runs north from the front (along -60, the rounded porch) to
the stage end (along 52.7) on the building's axis, about 9 degrees east of north; `out` runs east, toward Eje Central.
"""

RING = [
    (-99.141566, 19.435081), (-99.141606, 19.435087), (-99.141587, 19.435206), (-99.141634, 19.435213),
    (-99.141629, 19.435244), (-99.141642, 19.435252), (-99.141650, 19.435265), (-99.141655, 19.435281),
    (-99.141657, 19.435311), (-99.141653, 19.435326), (-99.141636, 19.435355), (-99.141624, 19.435365),
    (-99.141610, 19.435369), (-99.141605, 19.435401), (-99.141547, 19.435393), (-99.141500, 19.435682),
    (-99.141521, 19.435685), (-99.141485, 19.435909), (-99.141474, 19.435907), (-99.141467, 19.435932),
    (-99.141457, 19.435943), (-99.141433, 19.435956), (-99.141417, 19.435961), (-99.141403, 19.435961),
    (-99.141401, 19.435973), (-99.141247, 19.435950), (-99.141242, 19.435977), (-99.141124, 19.435959),
    (-99.141128, 19.435932), (-99.140974, 19.435908), (-99.140976, 19.435896), (-99.140946, 19.435887),
    (-99.140933, 19.435875), (-99.140926, 19.435862), (-99.140918, 19.435827), (-99.140908, 19.435826),
    (-99.140945, 19.435601), (-99.140971, 19.435605), (-99.141019, 19.435312), (-99.140957, 19.435303),
    (-99.140961, 19.435276), (-99.140950, 19.435268), (-99.140941, 19.435255), (-99.140936, 19.435239),
    (-99.140935, 19.435209), (-99.140938, 19.435195), (-99.140955, 19.435166), (-99.140968, 19.435156),
    (-99.140981, 19.435151), (-99.140986, 19.435124), (-99.141039, 19.435131), (-99.141059, 19.435005),
    (-99.141093, 19.435010), (-99.141099, 19.434978), (-99.141216, 19.434995), (-99.141214, 19.435007),
    (-99.141262, 19.435014), (-99.141266, 19.434990), (-99.141279, 19.434980), (-99.141312, 19.434967),
    (-99.141347, 19.434966), (-99.141375, 19.434977), (-99.141402, 19.434997), (-99.141412, 19.435012),
    (-99.141408, 19.435035), (-99.141457, 19.435042), (-99.141460, 19.435029), (-99.141572, 19.435045),
]


def draw(h):
    s = h.site(9, 19.4355, -99.14126)
    part = h.part
    o = [list(p) for p in RING]
    p = []
    # The outer ranges round the whole plan, to the balustrade over the cornice.
    p.append(part([*o, o[0]], 0, 22.5))
    # The raised core inside them, round the hall and stage, with skylights on its flat roof.
    p.append(part(s.box(-38, 44, -22, 22), 0, 25.0))
    # The south front: two corner pavilions with their attics, and the centre bay with its arch and pediment group.
    for k in (1, -1):
        p.append(part(s.ring([(-55.2, 17 * k), (-55.2, 24.4 * k), (-51.1, 24.4 * k), (-51.1, 28.7 * k),
                              (-40, 28.8 * k), (-40, 17 * k)]), 0, 25.0))
    p.append(part(s.box(-55, -37, -8.3, 8.3), 0, 29.5, 5.5, 'round'))
    # The rounded porch on columns in front of the centre bay, with its balcony.
    p.append(part(s.arc(-53.5, 0, 0.1, 7.2, 90, 270), 0, 11.0))
    # The dome: its square base, the tall drum with arched windows, the ribbed dome, the lantern and the eagle group.
    da = -27.0
    p.append(part(s.box(-37.5, -16.5, -13.5, 13.5), 0, 30.0))
    for k in (1, -1):
        p.append(part(s.box(-38.5, -35.5, 10 * k, 13 * k), 30.0, 36.5))
    p.append(part(s.circle(da, 0, 12.0), 30.0, 37.0))
    p.append(part(s.circle(da, 0, 11.4), 37.0, 44.5, 7.5, 'dome'))
    p.append(part(s.circle(da, 0, 2.6, 16), 44.5, 48.0))
    p.append(part(s.circle(da, 0, 1.6, 12), 48.0, 53.0, 5.0, 'cone'))
    # The lower domes on the east and west arms of the cross, on attics with oval windows.
    for k in (1, -1):
        p.append(part(s.box(-36, -18, 13.5 * k, 26 * k), 0, 27.5))
        p.append(part(s.circle(da, 19.5 * k, 6.6), 27.5, 33.5, 5.5, 'dome'))
    # The round side entrances halfway down the east and west fronts, each under a small cap.
    p.append(part(s.arc(-27, 34.0, 0.1, 4.8, -90, 90), 0, 20.0, 2.5, 'dome'))
    p.append(part(s.arc(-27, -34.0, 0.1, 4.8, 90, 270), 0, 20.0, 2.5, 'dome'))
    # The hall: a ribbed vault over Maroti's glass ceiling, running north from the dome to the stage.
    p.append(part(s.box(-16.5, 17.2, -13.0, 13.0), 25.0, 33.0, 7.0, 'round'))
    # The stage tower: a plain block with a wavy parapet, set inside the north ranges.
    p.append(part(s.box(17.2, 42.0, -16.5, 16.5), 0, 37.0))
    # The low back entrance on the north front.
    p.append(part(s.box(49.0, 52.7, -6.4, 6.2), 0, 14.0))
    mark = [
        '.....#.....',
        '.....#.....',
        '....###....',
        '...#####...',
        '..#######..',
        '.##.###.##.',
        '###########',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#...#.##',
        '###########',
    ]
    return {'o': [[*o, o[0]]], 'p': p, 'v': 9, 'g': mark}
