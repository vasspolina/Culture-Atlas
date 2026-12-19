"""Palazzo delle Esposizioni, Via Nazionale 194, Rome (Pio Piacentini, 1877-1883; restored by Costantino Dardi,
1981-1989, and by ABDR / Paolo Desideri, 2003-2007, who added the glass conservatory at the back).

Sources: OpenStreetMap's footprint (way 51930840), which matches the Esri aerial closely: a front block 63.7 m wide on
Via Nazionale and 54.6 m deep, and a narrower back block 50 m wide running on to Via Piacenza, 102.7 m in all. Photographs
on Wikimedia Commons: the front from Via Nazionale ("2013-04-11 Roma Palazzo delle Esposizioni.jpg", "Palais Expositions
- Rome (IT62) - 2021-08-25 - 1.jpg"), from the east ("Palazzo delle Esposizioni, Roma, 2014-11-08.jpg", "San Vitale e
Palazzo Esp..jpg") and from the corner of Via Milano ("Palazzo delle Esposizioni, Roma, 2014-11-08-2.jpg"). The aerial
gives the plan of the roof: the glazed central rotunda, two glass lanterns over the halls either side of the entrance,
rows of skylights over the side halls, and the flat glass roof of the conservatory at the back.

No heights are published. All are estimated from the photographs, scaled by people on the steps (street level = 0):
steps to the portico 2.4 m, the wings' entablature 13 m and balustrade 14.6 m, the main body set back behind them (the
cornice of the long flanks) 18 m, the arch's main cornice 20 m, its attic 23.5 m and the sculpture group to about 27 m;
the lanterns 22 m, the rotunda's glass dome about 24 m, the conservatory about 22 m.

`along` runs along the Via Nazionale front from its middle towards Via Milano (southwest); `out` runs from the front
back towards Via Piacenza (northwest). The front is at out = 0, the flanks at along = -32.1 (Via Genova side) and 31.6.
"""


def draw(h):
    s = h.site(227.6, 41.899246, 12.490479)
    part = h.part
    p = []
    # The steps up from Via Nazionale, and the podium the front stands on.
    p.append(part(s.box(-22, 22, -7, -3.5), 0, 1.2))
    p.append(part(s.box(-22, 22, -3.5, 0), 0, 2.4))
    # The front band: the long low wings with their order of pilasters, a balustrade above.
    p.append(part(s.box(-32.1, 31.6, 0, 6), 0, 13.0))
    p.append(part(s.box(-31.6, 31.1, 0.4, 6), 13.0, 14.6))
    # The triumphal arch: the frontispiece with its portico of paired columns, the attic, the sculpture group.
    p.append(part(s.box(-12.5, 12.5, -1.5, 9), 0, 20.0))
    p.append(part(s.box(-5.8, 5.8, -0.5, 7), 20.0, 23.5))
    p.append(part(s.box(-2.2, 2.2, 1, 4), 23.5, 27.0))
    # The main body behind the front: the halls, as tall as the long flanks on Via Milano and Via Genova.
    p.append(part(s.box(-32.1, 31.6, 6, 54.6), 0, 18.0))
    # The back block on to Via Piacenza.
    p.append(part(s.box(-25.1, 25.0, 54.6, 102.7), 0, 18.0))
    # The two glass lanterns over the halls either side of the entrance, their gable ends to the street.
    for a0, a1 in ((-27, -15), (14, 26)):
        p.append(part(s.box(a0, a1, 11, 28), 18.0, 22.0, 2.5, 'gabled'))
    # The central rotunda: a drum and its glass dome.
    p.append(part(s.box(-13, 10, 31, 54), 18.0, 19.5))
    p.append(part(s.circle(-1.5, 43, 7.5), 19.5, 20.5))
    p.append(part(s.circle(-1.5, 43, 6.0), 20.5, 24.0, 3.5, 'dome'))
    # The side halls: three rows of skylights each.
    for a0, a1 in ((-30, -17), (13, 29.5)):
        for o in (33, 40.5, 48):
            p.append(part(s.box(a0, a1, o, o + 5), 18.0, 19.8, 1.8, 'gabled'))
    # The long skylight down the middle of the back block.
    p.append(part(s.box(-7, 0, 56, 72), 18.0, 20.0, 2.0, 'round'))
    # The glass conservatory (ABDR, 2007) along the back, its flat glass roof over the restaurant.
    p.append(part(s.box(-25.1, 17, 86, 102.7), 18.0, 22.0))
    o = [[12.4894207, 41.8997754], [12.4898681, 41.9000784], [12.490263, 41.8997476], [12.4903316, 41.8997941],
         [12.4906091, 41.8995674], [12.4907102, 41.8994848], [12.4907654, 41.8994398], [12.4904796, 41.899246],
         [12.4901976, 41.8990547], [12.4897534, 41.8994176], [12.489811, 41.8994566], [12.4894207, 41.8997754]]
    # Its mark: the arch with its attic and sculpture between the lower wings, on the steps.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '..##...##..',
            '####...####',
            '#.#.....#.#',
            '#.#.....#.#',
            '###########',
            '###########']
    # The front faces southeast on to Via Nazionale: the camera looks northwest at it.
    return {'o': [o], 'p': p, 'v': 318, 'g': mark}
