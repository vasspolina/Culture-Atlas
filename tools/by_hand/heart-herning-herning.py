"""HEART, Herning Museum of Contemporary Art, Birk Centerpark, Herning (Steven Holl Architects, opened 9 September 2009).

A low white building of creased, cast-in-place concrete walls about 7 m high. Inside are two near-square galleries
set one behind the other on the long axis, one for the permanent collection and one for temporary shows. The lobby,
auditorium, cafe, library and offices sit in the loose rim around them. Over it lie five curved roof shells (the
"shirt sleeves", a nod to the town's shirt factories). They run the length of the building, bend as they go, and stand
apart on strips of clerestory glazing. Rounded grass berms and a long reflecting pool lie outside; they are landscape
and are not drawn.
Sources: the outline is OpenStreetMap's (way 469786358, named HEART, wikidata Q10522426), which agrees with the
architect's ground-floor plan. The galleries' corners come from that plan, as published by designboom, fitted to the
OSM outline. The shells' run and bends come from the site model photograph, an aerial photograph and the long section
(divisare, photographs Iwan Baan and Steven Holl Architects). The exterior views are designboom's pool-side photograph
and divisare's dusk photographs of the entrance and the pool front. Published figures: about 5,600 m2 gross,
1,470 m2 (15,812 sq ft) of galleries, five roof shells (Architectural Record). Every height is an estimate from the
section and the photographs: walls 6.5-7 m, shell crests 9-10.5 m.
`along` runs NNE (bearing 19) up the building's long axis, the axis the galleries are squared to; `out` runs ESE,
toward the entrance foyer on the east side. The origin is the record's pin, which sits on the building.
"""

import math

# OpenStreetMap's outline (way 469786358), [lon, lat].
OUTLINE = [[9.0222879, 56.13215], [9.0222745, 56.1321052], [9.0222403, 56.1319609], [9.0222477, 56.1318899],
           [9.0223057, 56.1318175], [9.0221176, 56.1317348], [9.0219452, 56.1315789], [9.021832, 56.1314378],
           [9.0217881, 56.1313402], [9.0215765, 56.1313836], [9.0215986, 56.1314265], [9.0213183, 56.1315252],
           [9.0212211, 56.1314452], [9.021024, 56.1315207], [9.0212575, 56.1316957], [9.021376, 56.1317812],
           [9.0214618, 56.1318271], [9.021315, 56.1318866], [9.0210863, 56.1320102], [9.0212426, 56.1320865],
           [9.0214417, 56.1319706], [9.0215262, 56.1320921], [9.0216134, 56.1321814], [9.0217418, 56.1322674],
           [9.0219312, 56.1321743], [9.0222879, 56.13215]]

# The five shells: centreline (along, out) and the crest height at each point; width 9.5 m each.
SLEEVES = [
    [(46, 19, 10.0), (16, 20, 10.5), (-10, 12, 9.5), (-47, 7, 9.0)],      # east, over the foyer
    [(46, 7, 9.5), (16, 9, 9.0), (-10, 2, 10.0), (-47, -3, 9.5)],
    [(42, -4, 10.5), (16, -2, 9.5), (-10, -9, 9.0), (-45, -13, 10.0)],
    [(36, -15, 9.5), (12, -13, 10.0), (-12, -20, 9.5), (-44, -24, 9.0)],
    [(14, -25, 9.0), (-8, -32, 9.5), (-40, -42, 10.0)],                   # west, swinging out over cafe and terrace
]
WIDTH = 9.5


def draw(h):
    s = h.site(19)
    part = h.part
    p = [part([list(q) for q in OUTLINE], 0, 6.5)]            # the creased-concrete rim

    # The two galleries (plan corners, fitted to the outline): tall boxes under the shells.
    p.append(part(s.ring([(-1, -27), (25.5, -24.5), (25.5, 6.5), (-1.5, 3.5)]), 0, 7.5))
    p.append(part(s.ring([(-4.5, -22), (-9.5, 5.5), (-43, -5), (-38.5, -33)]), 0, 7.5))

    # The shells: each bend a tube-roofed segment raised on clerestory glass.
    for line in SLEEVES:
        for (a0, o0, t0), (a1, o1, t1) in zip(line, line[1:]):
            da, do = a1 - a0, o1 - o0
            L = math.hypot(da, do)
            na, no = -do / L * WIDTH / 2, da / L * WIDTH / 2
            ring = s.ring([(a0 + na, o0 + no), (a1 + na, o1 + no), (a1 - na, o1 - no), (a0 - na, o0 - no)])
            top = round((t0 + t1) / 2, 1)
            p.append(part(ring, 6.5, top, round(top - 7.5, 1), 'round'))

    return {
        'o': [[list(q) for q in OUTLINE]],
        'p': p,
        'v': 290,
        'g': ['#....#....#',
              '##..###..##',
              '###########',
              '#.........#',
              '#.##...##.#',
              '#.##...##.#',
              '###########'],
    }
