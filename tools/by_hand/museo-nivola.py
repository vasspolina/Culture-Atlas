"""Museo Nivola, Via Gonare 2, Orani, Sardinia: the old village washhouse (lavatoio, built over the spring
Su Cantaru), restored for the museum by Peter Chermayeff and Umberto Floris and opened in 1995.

The museum is a group on the hillside below the village: the washhouse on the upper terrace, a lower pavilion with a
sawtooth glass roof (Chermayeff, 2004) in the park below, and Gianfranco Crisci's extension of 2012, white stepped
volumes partly cut into the slope at the far end of the forecourt. The pin (and OpenStreetMap's museum node) sits on
the washhouse, so only the washhouse is drawn.

The washhouse is one long hall: a rendered box with five tall round-arched windows down each long side and an arched
door in the end, a band of exposed stone courses above the cornice, and a low hipped roof of clay tiles on timber
trusses. Sources: Italian Wikipedia "Museo Nivola" (the three buildings, the trusses and arched openings);
OpenStreetMap way 296792810 (building=yes, no heights; the museum node 'Museo Nivola' lies inside it), whose 23.2 by
7.9 m rectangle is taken as the footprint. Photographs seen: Wikimedia Commons "Orani - Museo Nivola (2009)" and
"(2017)" (the south-east long side from across the valley, the extension and the sawtooth pavilion to the right) and
"Orani, museo Costantino Nivola (02)" (the long side and the stone band, seen from the forecourt).
Published: nothing on dimensions. Estimated from the photographs, scaled to the mapped length: the walls rise about
8 m to the cornice, the stone band about 1 m more, the roof about 1.8 m above that.

Frame: h.site(44.6) at the south corner of the mapped outline: `along` runs north-east down the long south-east
side, `out` runs south-east, so the hall lies at negative `out`.
"""

LAT, LON = 40.2469441, 9.1800527     # south corner of way 296792810
L, W = 23.2, 7.9


def draw(h):
    s = h.site(44.6, LAT, LON)
    part = h.part
    body = s.box(0, L, -W, 0)
    p = [
        part(s.box(-0.3, L + 0.3, -W - 0.3, 0.3), 0, 0.6),          # stone plinth on the terrace
        part(body, 0, 8.0),                                       # rendered hall
        part(s.box(-0.15, L + 0.15, -W - 0.15, 0.15), 7.8, 8.2),  # cornice
        part(s.box(0.1, L - 0.1, -W + 0.1, -0.1), 8.2, 9.2),       # band of exposed stone courses
        part(s.box(-0.2, L + 0.2, -W - 0.2, 0.2), 9.2, 11.0, 1.8, 'hipped'),   # tiled hipped roof
    ]
    return {
        'o': [body],
        'p': p,
        'v': 314.6,        # looking north-west at the long south-east side, as from across the valley
        'g': [
            "...........",
            "..#######..",
            ".#########.",
            ".#########.",
            ".#.#.#.#.#.",
            ".#.#.#.#.#.",
            ".#########.",
            ".#########.",
            "###########",
        ],
    }
