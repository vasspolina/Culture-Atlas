"""Panorama Museum, Am Schlachtberg 9, Bad Frankenhausen (architect Herbert Mueller, foundation stone 8 May 1974): the
round concrete building for Werner Tuebke's painting on the hill above the town, the fan-shaped block against its north
side, and the low entrance building on the south side, whose planted roof is level with the path round the drum.

Sources: the state survey's LoD2 building model as published in basemap.de 3D (BKG, 3D Tiles; buildings
DETHL52P0000lpA2, the drum and the fan, ...lpAY and ...lpAZ, the entrance building), with the same model set on the
terrain for the levels; OpenStreetMap relations 3169411 and 3166495, whose plan agrees with it to about a metre; the
Thuringian aerial photograph (geoproxy DOP, from above). Three Flickr photographs: an aerial view from the east-north-east
("Panorama Museum Bad Frankenhausen": white panels between ribs, a band with square openings under the rim, a recessed dark
foot, a nearly flat white roof with a small lantern, two white pavilions on the entrance building's roof), the entrance
front from the south, and the entrance building with the drum behind from the south-west.

Levels: the hill rises from the entrance court (about 256.7 m) to the path round the drum (about 262.6 m, the entrance
building's roof). The model stands on one level, that of the entrance court, so seen from the north the drum is about
6 m too tall; that lowest part is drawn as a plain cylinder. Measured, above the court: entrance building 6.0 m, fan
13.3 m, the drum's rim 32.2 m, its lantern 35.3 m; the drum about 45 m across. A published height of about 18 m for the rotunda cannot be the outside of the drum, which
the survey and the photograph from the court (scaled by the entrance front) both put near 26 m above the path.
Estimates: the foot of the drum and the depth of its band, the lantern's width, the pavilions' height (about 3.5 m).

`along` runs east (bearing 90) and `out` south, from (51.3658, 11.1034). The drum's centre is at (-0.2, -26.6).
"""

C = (-0.2, -26.6)
FAN = [(10.8, -44.0), (17.3, -55.0), (10.5, -59.1), (6.7, -59.9), (-1.4, -61.0), (-9.3, -60.0), (-13.4, -58.8), (-20.8, -54.9),
       (-26.4, -49.6), (-18.1, -40.7), (-12.0, -38.0), (8.0, -38.0)]


def draw(h):
    s = h.site(90, 51.3658, 11.1034)
    part = h.part
    p = []
    # The drum: the part below the path (in the ground in reality), a recessed foot, the ribbed shaft, the band under the rim, a nearly flat roof, the lantern.
    p.append(part(s.circle(*C, 22.2, 48), 0, 6.0))
    p.append(part(s.circle(*C, 20.0, 48), 6.0, 9.2))
    p.append(part(s.circle(*C, 22.2, 48), 9.2, 28.6))
    p.append(part(s.circle(*C, 22.9, 48), 28.6, 32.2))
    p.append(part(s.circle(*C, 22.2, 48), 32.2, 33.4, 1.2, 'cone'))
    p.append(part(s.circle(*C, 2.3, 16), 32.6, 35.3))
    # The fan against its north side.
    p.append(part(s.ring(FAN), 0, 13.3))
    # The entrance building, its lower ends, and the two pavilions on its planted roof.
    p.append(part(s.ring([(-28.7, 8.4), (26.7, 8.0), (28.0, 8.0), (28.0, 21.0), (26.9, 21.0), (26.9, 33.4), (-28.6, 33.8)]), 0, 6.0))
    p.append(part(s.box(28.0, 39.0, 14.1, 20.9), 0, 4.3))
    p.append(part(s.box(-30.8, -28.7, 8.5, 20.1), 0, 9.5))
    p.append(part(s.ring([(-33.1, 29.8), (-28.6, 29.8), (-28.6, 33.8), (-27.3, 33.8), (-27.3, 36.7), (-33.0, 36.7)]), 0, 3.3))
    p.append(part(s.box(-28.7, -13.8, 8.4, 20.0), 6.0, 9.5))
    p.append(part(s.box(15.2, 28.0, 8.0, 20.0), 6.0, 9.5))
    return {
        'o': [s.circle(*C, 22.9, 48), s.ring(FAN),
              s.ring([(-30.8, 8.5), (28.0, 8.0), (28.0, 14.1), (39.0, 14.1), (39.0, 20.9), (26.9, 21.0), (26.9, 33.4), (-27.3, 33.8),
                      (-27.3, 36.7), (-33.0, 36.7), (-33.1, 29.8), (-28.6, 29.8), (-28.6, 20.1), (-30.8, 20.1)])],
        'p': p,
        'v': 0,   # looking north from the entrance court: the low front with the drum over it
        'g': [
            '....###....',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
        ],
    }
