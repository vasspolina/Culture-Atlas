"""Palazzo Ducale, Venice (Doge's Palace; the Molo wing from 1340, the Piazzetta wing from 1424 under Francesco Foscari,
the east wing on the Rio di Palazzo rebuilt by Antonio Rizzo after the fire of 1483 and finished about 1560; Porta della
Carta by Giovanni and Bartolomeo Bon, 1438 to 1442).

OpenStreetMap maps the palace well (way 138803915 with fourteen building parts, copied below as OUTLINE and PARTS as
they stood on 18 Dec 2026): three wings round the courtyard, the fourth side the flank of San Marco, the wings standing
to about 25 m with low hipped and gabled roofs of 3 to 5 m above, the Androne Foscari and the Scala dei Giganti on
the courtyard's north side, and the east wing running on north along the rio behind the basilica. Those outlines
and heights are kept as they are; they agree with the published facade lengths (Molo 71.5 m, Piazzetta 75 m;
here 73.6 m and 77 m between the mapped corners) and with photographs of the Piazzetta front (Wikimedia Commons,
"Palazzo Ducale (Venice).jpg", from the Molo by the column of San Marco), where the two arcaded storeys and the solid
upper wall are of about equal height. No overall height is published that I found; 25 m to the parapet and 28 to 30 m
to the roof ridges are OpenStreetMap's figures and fit the photograph's proportions. Added: the Porta della Carta, which
the map leaves as a gap between the palace's north-west corner and the basilica, standing to about the palace's
parapet with its pointed crown (estimated 18 m to the cornice, 24 m to the top); and the Ponte dei Sospiri over the Rio
di Palazzo from the east wing to the Prigioni, on the bridge's mapped position (estimated 5 m to its underside, 11 m to
its crown). `along` runs north up the Piazzetta front from the palace's south-west corner on the Molo; `out` runs east
along the Molo front to the Rio di Palazzo (out = 74 to 80) and the Ponte della Paglia.
"""

# OpenStreetMap's outline (way 138803915) and its fourteen building parts, as mapped on 18 Dec 2026.
OUTLINE = [[12.33975, 45.43417], [12.339817, 45.434184], [12.339791, 45.43425], [12.340182, 45.434326], [12.340203, 45.434269], [12.340209, 45.434265], [12.340219, 45.434266], [12.340228, 45.434244], [12.34013, 45.434225], [12.340126, 45.434234], [12.339977, 45.434205], [12.340143, 45.433773], [12.340573, 45.433859], [12.340403, 45.434293], [12.340372, 45.434287], [12.340364, 45.434308], [12.340248, 45.434286], [12.340233, 45.434324], [12.340348, 45.434346], [12.340335, 45.434379], [12.340366, 45.434386], [12.340343, 45.434451], [12.340156, 45.434414], [12.340153, 45.434421], [12.340142, 45.434419], [12.340123, 45.434466], [12.340321, 45.434506], [12.340291, 45.434585], [12.340478, 45.434621], [12.340449, 45.434696], [12.340427, 45.434691], [12.340396, 45.434771], [12.340354, 45.434762], [12.340322, 45.434837], [12.340487, 45.434873], [12.340468, 45.434923], [12.340505, 45.434925], [12.340524, 45.434881], [12.340796, 45.434067], [12.340873, 45.433863], [12.340852, 45.433859], [12.340923, 45.433682], [12.340016, 45.433502], [12.339973, 45.4336], [12.33975, 45.43417]]
PARTS = [
    [[[[12.340016, 45.433502], [12.340923, 45.433682], [12.340852, 45.433859], [12.340651, 45.433818], [12.340573, 45.433859], [12.340143, 45.433773], [12.339973, 45.4336], [12.340016, 45.433502]]], 0, 30.0, 5.0, 'hipped', None, 0],
    [[[[12.340735, 45.434242], [12.340796, 45.434067], [12.340873, 45.433863], [12.340651, 45.433818], [12.340573, 45.433859], [12.340448, 45.434188], [12.340735, 45.434242]]], 0, 29.0, 4.0, 'gabled', None, 0],
    [[[[12.33975, 45.43417], [12.339973, 45.434214], [12.339977, 45.434205], [12.340143, 45.433773], [12.339973, 45.4336], [12.33975, 45.43417]]], 0, 28.0, 3.0, 'hipped', None, 0],
    [[[[12.340449, 45.434696], [12.340576, 45.434726], [12.340625, 45.434574], [12.340505, 45.434553], [12.340449, 45.434696]]], 0, 28.0, 4.0, 'skillion', 76, 0],
    [[[[12.340427, 45.434691], [12.340576, 45.434726], [12.340524, 45.434881], [12.340322, 45.434837], [12.340354, 45.434762], [12.340396, 45.434771], [12.340427, 45.434691]]], 0, 27.0, 3.0, 'hipped', None, 0],
    [[[[12.339947, 45.43428], [12.339973, 45.434214], [12.339817, 45.434184], [12.339791, 45.43425], [12.339947, 45.43428]]], 0, 17.0, 0, '', None, 0],
    [[[[12.34013, 45.434225], [12.340096, 45.434309], [12.340195, 45.434328], [12.340228, 45.434244], [12.34013, 45.434225]]], 0, 17.0, 0, '', None, 0],
    [[[[12.339977, 45.434205], [12.339947, 45.43428], [12.340096, 45.434309], [12.340126, 45.434234], [12.339977, 45.434205]]], 0, 12.0, 0, '', None, 0],
    [[[[12.340233, 45.434324], [12.340348, 45.434346], [12.340364, 45.434308], [12.340248, 45.434286], [12.340233, 45.434324]]], 0, 6.0, 6.0, 'skillion', 254, 0],
    [[[[12.340366, 45.434386], [12.340403, 45.434293], [12.340372, 45.434287], [12.340335, 45.434379], [12.340366, 45.434386]]], 0, 6.0, 0, '', None, 0],
    [[[[12.340123, 45.434466], [12.340321, 45.434506], [12.340343, 45.434451], [12.340156, 45.434414], [12.340153, 45.434421], [12.340142, 45.434419], [12.340123, 45.434466]]], 0, 14.0, 0, '', None, 0],
    [[[[12.340291, 45.434585], [12.340418, 45.434537], [12.340317, 45.434519], [12.340291, 45.434585]]], 0, 28.0, 3.0, 'skillion', 256, 0],
    [[[[12.340505, 45.434553], [12.340418, 45.434537], [12.340291, 45.434585], [12.340478, 45.434621], [12.340505, 45.434553]]], 0, 28.0, 3.0, 'skillion', 346, 0],
    [[[[12.340448, 45.434188], [12.340317, 45.434519], [12.340625, 45.434574], [12.340735, 45.434242], [12.340448, 45.434188]]], 0, 29.0, 4.0, 'gabled', None, 0],
]


def draw(h):
    s = h.site(344, 45.433502, 12.340016)
    part = h.part
    # The outline as mapped, with the gap where the Porta della Carta stands closed: its second and third corners,
    # stepped back 6 m from the Piazzetta front, give way to one corner on the front line.
    ring = [OUTLINE[0], s.at(84.9, 0.6)] + OUTLINE[3:]
    p = [list(q) for q in PARTS]
    # Porta della Carta, between the palace and the basilica's treasury, flush with the Piazzetta front.
    p.append(part(s.box(77.2, 84.9, 0.5, 6.0), 0, 18.0))
    p.append(part(s.box(78.4, 83.7, 1.0, 5.5), 18.0, 24.0, 6.0, 'pyramidal'))
    # Ponte dei Sospiri, across the Rio di Palazzo to the prisons.
    p.append(part(s.box(39.2, 44.0, 77.0, 85.0), 5.0, 11.0, 1.5, 'gabled'))
    # Its mark: the Molo front, the parapet's merlons, the solid upper wall with its tall windows, the loggia and the
    # portico.
    mark = ['#.#.#.#.#.#',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the Bacino off the Molo, looking north-north-east: the Molo front, with the Piazzetta front aslant.
    return {'o': [ring], 'p': p, 'v': 15, 'g': mark}
