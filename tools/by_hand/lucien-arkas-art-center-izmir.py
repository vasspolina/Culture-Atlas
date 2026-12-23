"""Lucien Arkas Sanat Merkezi (LASM), Izmir: Arkas Sanat's seventh venue, opened in April 2026 in the shopping street
(the "carsi") of Mistral Izmir, Bayrakli. Mistral Izmir is a mixed-use complex by DNA Mimarlik with Progetto CMR and
Maer & Partners, built 2014 to 2017: the Mistral Office Tower (48 floors), the Mistral Residence Tower (38 floors) and,
between and under them, a low block of shops, restaurants and terraces along the Manda Cayi canal. The centre has no
building of its own (arkassanat.com: in the carsi part of the Mistral building), so the whole complex is drawn, as the
building the centre sits in. It is not the Arkas Art Center in the former French consulate on the Kordon.

Sources: OpenStreetMap (ways 1304501848 and 1304501849, the two towers' outlines, with heights 216 m and 154 m and the
floor counts; the podium is not mapped), tr.wikipedia "Mistral Ofis Kulesi" (216 m to the antenna, 48 floors, DNA
Mimarlik, 2017), Wikimedia Commons "Mistral Izmir Kuleleri.jpg" and "Mistral Izmir (sagda) ve Ege Perla (solda).jpg"
(the towers from the south and west: the office tower a twisting faceted glass shaft with a lattice crown and a short
mast, the residence tower a striped slab of curving balconies with an open steel crown), and Esri World Imagery for
the podium's plan: a white-roofed block from the foot of the residence tower to beyond the office tower, with light
wells and roof courts, a pool deck at its east end, and an open forecourt and parking on the south side.

Published: 216 m to the office tower's antenna, 154 m for the residence tower (OpenStreetMap; Wikipedia gives the
216 m). Estimated: the office tower's roof and crown at 204 and 211 m, the residence tower's crown from 148 m, the
podium 16 m (about three storeys of shops; the centre is on its first floor), the west block of the podium 19 m.
The towers' twist and facets are left out (a stepped version read as shelves). Tower outlines are
OpenStreetMap's (they match the tower feet in the imagery); the podium ring was traced from the imagery.

Positions are in [lon, lat]; `along` (bearing 82) runs with the podium's long north front on the canal, `out` south
towards the Ankara Asfalti. The pin stands on the podium, between the two towers.
"""

OFFICE = [[27.179179, 38.448055], [27.179263, 38.448128], [27.17936, 38.448147], [27.179424, 38.448204],
          [27.179522, 38.448228], [27.179587, 38.448178], [27.179593, 38.448092], [27.179644, 38.448067],
          [27.179666, 38.447985], [27.179594, 38.447937], [27.17951, 38.447923], [27.179442, 38.447872],
          [27.179299, 38.447844], [27.179252, 38.447922], [27.179179, 38.447983], [27.179179, 38.448055]]
RESIDENCE = [[27.177785, 38.448032], [27.177753, 38.447762], [27.178011, 38.447743], [27.178044, 38.448013],
             [27.177785, 38.448032]]


def scaled(ring, k):
    pts = ring[:-1]
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    r = [[round(cx + (x - cx) * k, 6), round(cy + (y - cy) * k, 6)] for x, y in pts]
    return r + [r[0]]


def draw(h):
    s = h.site(82, 38.44795, 27.1785)
    part = h.part
    # The podium, traced from the imagery (crop pixels converted to [lon, lat]).
    podium = [[27.177169, 38.447932], [27.178094, 38.448047], [27.179623, 38.448205], [27.179811, 38.447942],
              [27.179543, 38.447816], [27.179006, 38.447585], [27.178068, 38.447638], [27.177665, 38.447606],
              [27.177169, 38.447711]]
    podium = podium + [podium[0]]
    west = [[27.177169, 38.447932], [27.177692, 38.447995], [27.177692, 38.447617], [27.177169, 38.447711]]
    west = west + [west[0]]
    p = [part(podium, 0, 16), part(west, 0, 19)]
    # The grey raised roof over the middle of the podium, west of the office tower.
    p.append(part([[27.17855, 38.4481], [27.179006, 38.448131], [27.179006, 38.4479], [27.178577, 38.44789]] + [[27.17855, 38.4481]], 16, 19))
    # Office tower: faceted glass shaft, lattice crown, mast.
    p.append(part(OFFICE, 0, 204))
    p.append(part(scaled(OFFICE, 0.85), 204, 211))
    p.append(part(s.circle(*s.of([27.17945, 38.44805]), 1.2, 8), 211, 216, 5, 'cone'))
    # Residence tower: slab of balconies, open steel crown.
    p.append(part(RESIDENCE, 0, 148))
    p.append(part(scaled(RESIDENCE, 0.92), 148, 154))
    return {
        'o': [podium],
        'p': p,
        'v': 20,
        'g': [
            '....#......',
            '...##......',
            '...##......',
            '...##..##..',
            '...##..##..',
            '..##...##..',
            '..##...##..',
            '...##..##..',
            '...##..##..',
            '###########',
            '###########',
        ],
    }
