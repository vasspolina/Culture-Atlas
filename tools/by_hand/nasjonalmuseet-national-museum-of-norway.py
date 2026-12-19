"""Nasjonalmuseet, Brynjulf Bulls plass 3, Oslo (Klaus Schuwerk, Kleihues + Schuwerk; competition 2010, opened 11 June 2022).

From OpenStreetMap's footprint (the multipolygon "Nasjonalmuseet" and its three parts), Esri aerial imagery of the roofs,
and Wikimedia Commons photographs: "Nasjonalmuseet med hovedinngangen.jpg" (the entrance front on the square towards the
old Vestbanen station), "Nasjonalmuseet sett fra krysset Olav Vs gate og Dronning Mauds gate.jpg" and "Nasjonalmuseet juni
2019.jpg" (the north-east end), "Nye Nasjonalmuseet i Vika, Oslo (2021).jpg" and the "Nye Nasjonalmuseet (2022)" series
(the south-west end and the long fronts), "Nasjonalmuseet på Vestbanen, Oslo.jpg" (the office block from Dronning Mauds gate).
The building is a low slate-clad mass, about 14 m high, with two loggias cut into its ends; the Light Hall, a long box clad
in pale marble glass, stands on it along the square side; a taller office block with three window bands runs the length of
the north-west side, with a narrower, slightly lower strip between it and the galleries; the south-west wing holds a
courtyard. Published: the Light Hall is 133 m long with a clear height of 7 m (Store norske leksikon), which the mapped
part matches (133 m by 23 m). Estimated: the low mass 14 m (OpenStreetMap), the Light Hall's top 24 m (OpenStreetMap; the
photographs show it about two-thirds again as tall as the slate beneath), the office block 27 m and the strip 23 m (mapped
at 30 m and 25 m; the photographs from the north-east show the office block only a little above the Light Hall). The plan is
OpenStreetMap's, which fits the roofs once the aerial's lean is allowed for. `along` runs north-east along the Dronning
Mauds gate front from the building's west corner; `out` runs south-east, towards the square and the harbour.
"""


def draw(h):
    s = h.site(47.1, 59.911581, 10.727305)
    part = h.part
    p = []
    # The low slate mass: everything outside the office block and the strip, to the outline's front on the square (with its
    # forward step towards the station) and the slanting north-east end with its loggia.
    p.append(part(s.ring([(2.9, 37.0), (138.1, 36.7), (138.1, 12.9), (134.5, 13.0), (134.4, -0.2), (135.8, -0.1),
                          (164.2, 71.9), (142.6, 81.2), (98.5, 81.1), (98.5, 77.4), (52.0, 77.8), (6.0, 77.8)]), 0, 14.0))
    # The south-west wing round its courtyard (22 to 35 along, 85 to 113 out).
    p.append(part(s.ring([(6.0, 77.8), (22.0, 77.8), (22.0, 127.0), (9.8, 127.0)]), 0, 14.0))
    p.append(part(s.box(35.2, 52.3, 77.8, 126.8), 0, 14.0))
    p.append(part(s.box(22.0, 35.2, 77.8, 85.2), 0, 14.0))
    p.append(part(s.box(22.0, 35.2, 113.3, 127.0), 0, 14.0))
    # The office block along Dronning Mauds gate, and the lower strip behind it.
    p.append(part(s.ring([(0.0, 0.0), (134.4, -0.2), (134.5, 27.9), (2.2, 28.1)]), 0, 27.0))
    p.append(part(s.ring([(2.2, 28.1), (134.5, 27.9), (134.5, 13.0), (138.1, 12.9), (138.1, 36.7), (2.9, 37.0)]), 0, 23.0))
    # The Light Hall: 133 m by 23 m, standing on the slate along the square side.
    p.append(part(s.box(8.9, 141.9, 52.3, 75.2), 14.0, 24.0))
    outline = [(0.0, 0.0), (135.8, -0.1), (164.2, 71.9), (142.6, 81.2), (98.5, 81.1), (98.5, 77.4), (52.0, 77.8),
               (52.3, 126.7), (9.8, 127.0)]
    # Its mark: the pale Light Hall on the long slate base, the entrance glazing below.
    mark = ['.#########.',
            '.#.......#.',
            '.#.......#.',
            '###########',
            '#.........#',
            '#.####....#',
            '#.####....#',
            '###########']
    # Seen from the square and the harbour, as in the photographs of the entrance: the camera looks north-west.
    return {'o': [s.ring(outline)], 'p': p, 'v': 317, 'g': mark}
