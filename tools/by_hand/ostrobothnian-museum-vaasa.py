"""Ostrobothnian Museum, Museokatu 3, Vaasa: a long two-storey museum of 1930 with a square tower, and a flat exhibition hall beside it.

The plastered wing under a low saddle roof is by Eino Forsman (designed 1927, opened 1930); at its inner north corner stands the tower with
an open-looking top storey of three bays a side. The exhibition hall, designed by Erik Kråkström (1967), is a closed box on a glazed ground
floor, joined to the tower by a low passage. Architects and dates from English Wikipedia as quoted by a web search and the city's museum page.

Measured: wing ridge 11.4 m and eaves 9.7, tower 26.1 with its ledge at 21.4, hall 9.8, its low rear part 3.9, the passage 4.1, all from the
National Land Survey of Finland's open laser scans of 2018 and 2021, above the paving of the front court (10.9 m above sea; the park behind
the wing lies up to 2.5 m lower). The scans also give the plan: the tower is wider (7.7 m) and the hall narrower than on OpenStreetMap.
Estimated from photographs: the hall's glazed storey (3 m high, set back 0.6 m), the depth of the tower's cornices.
Not drawn: the rail along the ridge, the mast, roof plant, chimneys, the court's hedges and sculpture.

`along` runs south-south-east with the long wing (bearing 158.8), `out` towards the park behind it. The court lies at negative `out`.
"""


def draw(h):
    s = h.site(158.8, 63.0993, 21.602)
    p = []
    # the wing: two roof faces meeting at the ridge
    r, e0, e1 = 12.35, 5.6, 20.5
    p.append([[s.box(-57.4, -3.1, e0, r)], 0, 11.38, 1.54, 'skillion', 68.8, 0])
    p.append([[s.box(-57.4, -3.1, r, e1)], 0, 11.38, 1.84, 'skillion', 248.8, 0])
    # the tower
    a0, a1, o0, o1 = -51.6, -43.9, -.5, 7.0
    box = lambda d: s.box(a0 - d, a1 + d, o0 - d, o1 + d)
    p.append(h.part(box(0), 0, 21.1))
    p.append(h.part(box(.2), 21.1, 21.4))
    p.append(h.part(box(-.05), 21.4, 25.1))
    p.append(h.part(box(.4), 25.1, 26.1, .5, 'pyramidal'))
    # the passage, then the exhibition hall and its low rear part
    p.append(h.part(s.box(-51.8, -45.0, -6.8, -.5), 0, 4.1))
    p.append(h.part(s.box(-65.3, -40.8, -22.0, -6.8), 0, 3.0))
    p.append(h.part(s.box(-65.3, -40.2, -22.6, -6.2), 3.0, 9.8))
    p.append(h.part(s.box(-71.8, -65.3, -22.6, -6.2), 0, 3.9))
    outline = [s.ring([(-57.4, 5.6), (-51.6, 5.6), (-51.6, -6.2), (-71.8, -6.2), (-71.8, -22.6), (-40.2, -22.6), (-40.2, -6.2), (-45.0, -6.2),
                       (-45.0, -.5), (-43.9, -.5), (-43.9, 5.6), (-3.1, 5.6), (-3.1, 20.5), (-57.4, 20.5)])]
    mark = ['.....###...', '.....#.#...', '.....###...', '.....###...', '.....###...', '.....###...', '########...', '#.#.########', '########.###', '#.#.########']
    mark = [m[:11] for m in mark]
    return {'o': outline, 'p': p, 'v': 285, 'g': mark}
