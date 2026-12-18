"""Musée des Civilisations Noires, Dakar (opened 6 December 2018; built by Shanghai Construction Group with Chinese funding).

A round building said to take its form from the impluvium houses of Casamance. French Wikipedia gives 13 785 m2 on four
levels; no published source found gives its height or diameter. Sources: the view of the entrance portico
(Wikimedia Commons, "Musée des civilisations noires 2022.jpg"), Esri World Imagery seen from above, and OpenStreetMap
(way 496182485, which carries the museum's name and Wikidata item, and the node tagged entrance on its north-north-west
side, with the ticket office beside it). The museum faces the Grand Théâtre National across the esplanade.

What the photograph shows: a drum whose upper part is a deep band of pale horizontal stone courses, widening as it rises,
over a tall portico where it stands on a row of round banded columns in front of a recessed glazed wall, on a flight of
steps. Away from the portico the stone wall comes down to a low glazed base. Above the band, set back, rises a second,
smaller drum with a copper-coloured rim of clerestory windows (the top level's hall; the light well is under it).
From above, the inner drum is about 58 m across, sits about 9 m north of the middle, and is ringed by a lower flat roof.

Published: the four levels and the floor area. Measured: the footprint (OpenStreetMap's ring, about 86 m across, centred
1.8 m south of the pin; the pin stands on the building) and the inner drum and the band's spread (about 93 m across) from
the imagery. Estimated from the photograph, using people at the door for scale: the columns about 12 m, the band's top
18.5 m, the crown 23.5 m; the portico's width (84 degrees of the ring) and its seven columns are a guess from one view.
`along` runs north and `out` runs east, from the pin; angles in the arcs are compass bearings round the drum's middle.
"""
import math


def draw(h):
    s = h.site(0)
    ca, co = -1.8, -0.15            # the drum's middle, as OpenStreetMap's ring gives it
    p0, p1 = -76.0, 8.0            # the portico, centred on the entrance at bearing 326
    part = h.part

    p = []
    # Away from the portico: a low glazed base, then the stone wall up to the band.
    p.append(part(s.arc(ca, co, 37.0, 42.0, p1, 360 + p0, 48), 0, 4.0))
    p.append(part(s.arc(ca, co, 37.0, 43.0, p1, 360 + p0, 48), 4.0, 11.8))
    # The portico: steps across its front, the glazed wall set well back, and seven tall columns.
    p.append(part(s.arc(ca, co, 36.0, 45.0, p0, p1), 0, 0.9))
    p.append(part(s.arc(ca, co, 32.0, 36.0, p0, p1), 0.9, 11.8))
    for k in range(7):
        b = math.radians(-34.0 + (k - 3) * 12.5)
        p.append(part(s.circle(ca + 42.6 * math.cos(b), co + 42.6 * math.sin(b), 0.8, 12), 0.9, 11.8))
    # The band of stone courses, widening as it rises, all the way round.
    p.append(part(s.circle(ca, co, 43.0, 48), 11.8, 12.0))
    z = 12.0
    for radius, height in ((44.0, 1.6), (44.6, 1.6), (45.2, 1.6), (45.8, 1.7)):
        p.append(part(s.circle(ca, co, radius, 48), z, round(z + height, 1)))
        z = round(z + height, 1)
    # The top level: the inner drum north of the middle, and its rim of clerestory windows.
    ia, io = ca + 9.0, co - 0.6
    p.append(part(s.circle(ia, io, 29.0, 40), z, 22.0))
    p.append(part(s.circle(ia, io, 29.5, 40), 22.0, 23.5))
    # The ground it covers, as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(30.5, 28.8), (38.7, 17.3), (42.8, 3.9), (42.3, -10.2), (37.3, -23.3), (28.4, -34.2), (16.4, -41.6), (2.8, -44.8),
               (-11.2, -43.4), (-24.0, -37.5), (-34.3, -27.9), (-40.5, -16.6), (-43.1, -3.9), (-41.8, 9.0), (-36.8, 20.9),
               (-28.4, 30.8), (-23.8, 33.7), (-17.5, 37.7), (-5.0, 41.2), (7.9, 40.7), (20.1, 36.4)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # Its mark: the entrance front, the crown over the widening band, standing on its columns and steps.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    # The entrance faces the Grand Théâtre to the north-north-west: the camera looks south-south-east at it.
    return {'o': [o + [o[0]]], 'p': p, 'v': 146, 'g': mark}
