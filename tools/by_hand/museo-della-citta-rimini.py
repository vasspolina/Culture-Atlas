"""Museo della Citta "Luigi Tonini", Via Tonini, Rimini: the former Jesuit college, 1746 to 1755, by Alfonso Torreggiani; a hospital until the 1970s,
restored by Pier Luigi Foschi and open as the museum since 1990. One long brick range of three storeys on the street, a second behind it at right angles,
and a stub beside the church; they hold the garden court with the Roman stones on three sides.

Measured, from Emilia-Romagna's open data: the walls (the region's topographic map; the 2023 aerial agrees) and the roofs (2 m surface model of 2008 against
the lidar ground, good to about 1 m), counted from the paving of Via Tonini, 4.3 m above the sea: ridges 22 and 22.7, about 19.2 at the eaves. The map
itself gives 13 m for the building, which the photographs contradict: against the door the wall stands about 19 m high.
Estimated: the eaves, read back from the slopes of the roofs; the height of the low annex by the church, 12.6.
Left out: the church of the Jesuits at the corner, a parish church, and the lower range that closes the court at the back, which no source gives to the museum.

`along` runs north-west (bearing 315), `out` north-east, away from the street.
"""
import math


def draw(h):
    s = h.site(-45, 44.0626144, 12.5669794)
    r, part = s.ring, h.part
    E = 19.2

    def lean(ring, high, falls):
        q = part(r(ring), E, high, round(high - E, 2), 'skillion')
        q[5] = falls
        return q
    UP, DOWN, STREET, BACK = 315, 135, 225, 45
    # the corner beside the church is rounded
    bend = [(-16.2 + 1.7 * math.cos(math.radians(d)), -6.1 + 1.7 * math.sin(math.radians(d))) for d in (180, 202, 225, 248, 270)]
    walls = bend + [(45, -10.4), (45.5, 1.2), (46, 7.3), (39.3, 7.6), (39, 1.5), (30.7, 1.9), (33.7, 45), (19.5, 45), (17.2, 2.5), (-7, 3.4), (-6.5, 11.6), (-16.6, 11.6)]
    p = [part(r(walls), 0, E),
         part(r([(-16.6, 11.6), (-6.5, 11.6), (-6.2, 15.9), (-10.7, 16.9), (-16, 17.2)]), 0, 12.6)]
    A, B, C = (-11.8, -2.2), (39.4, -4.4), (24.2, -3.8)      # ridge of the street range; where the back wing joins
    p += [lean([(-18.3, -8.5), (45.9, -11.2), B, A], 22, STREET),
          lean([(-6, 4.2), (39.4, 2.3), B, A], 22, BACK),
          lean([(45.9, -11.2), (46.4, 1.9), B], 22, UP),
          # back wing
          lean([C, (26.6, 45.6), (18.7, 45.6), (16.4, 1.9)], 22.7, DOWN),
          lean([C, (26.6, 45.6), (34.5, 45.6), (31.4, 1.2)], 22.7, UP),
          # stub beside the church
          lean([(-18.4, -8.5), A, (-11.5, 7), (-17.2, 12.3)], 22, DOWN),
          lean([A, (-11.5, 7), (-5.8, 12.3), (-6.3, 3.2)], 22, UP),
          lean([(-11.5, 7), (-17.2, 12.3), (-5.8, 12.3)], 22, BACK),
          # small block at the far end
          lean([(42.3, -1), (42.6, 5), (38.5, 8.3), (38.3, .5)], 20.6, DOWN),
          lean([(42.3, -1), (42.6, 5), (46.8, 8), (46.4, .5)], 20.6, UP),
          lean([(42.6, 5), (38.5, 8.3), (46.8, 8)], 20.6, BACK)]
    return {'o': [r(walls)], 'p': p, 'v': 12,
            'g': ['###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#######...#',
                  '#######...#']}
