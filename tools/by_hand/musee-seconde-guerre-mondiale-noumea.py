"""Musee de la Seconde Guerre mondiale en Nouvelle-Caledonie, 14 avenue Paul Doumer, Noumea: a "demi-lune", one of the
US Army's half-round corrugated huts of 1943, kept on its plot and opened as the town's war museum in 2013.

Sources: OpenStreetMap (way 109506923, named as the museum at number 14) for the plan, 34 by 13.6 m; Esri aerial (one
long half-round roof; there the hut lies some 4 m further north than mapped, the mapped place is kept so it sits with
its mapped neighbours); photographs from the town's own page (noumea.nc), Nouvelle-Caledonie Tourisme and visitors'
pages, which show the museum's name cast in the concrete at the door in the long side and the whole hut from the crossing.
Nothing is published. The height, 6.8 m, is half the mapped width, as a half-round section has it; the end wall in the
photographs stands a little over three times its 2.1 m door, which agrees.
The concrete blade that carries the name at the door is a sign and is left out.
`along` runs east with the avenue (bearing 90, the hut itself lies at about 86); `out` runs south, away from it.
"""


def draw(h):
    s = h.site(90, -22.268272, 166.439429)
    ring = s.ring([(12.2, -2.8), (13.4, 10.6), (-20.4, 13.0), (-21.4, -0.8)])
    return {'o': [ring], 'p': [h.part(ring, 0, 6.8, 6.6, 'round')], 'v': 225, 'g': [
        '...#####...',
        '.#########.',
        '###########',
        '###.###.###',
        '###########',
        '####...####',
        '####...####']}
