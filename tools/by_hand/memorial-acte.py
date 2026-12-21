"""Mémorial ACTe, Darboussier, Pointe-à-Pitre (BMC: Pascal Berthelot and Jean-Michel Mocka-Célestine, with
Atelier Doré/Marton; chosen 2008, opened 2015; footbridge by Marc Mimram).

"Silver roots on a black box": a long black granite volume along the shore of the old Darboussier sugar works, its top
wrapped in a deep band of white metal lattice; two buildings round a central round patio, with a glazed foyer between
them on the sea side. Sources: the French Wikipedia article (7,800 m2 of floor on 1.2 ha; footbridge 275 m long,
11.5 m high), France.fr (the building 240 m long), PSS-archi (total height about 20 m, an estimate), Wikimedia Commons
photographs ("Mémorial ACTe en Guadeloupe.jpg" from the water, "Pointe-à-pitre ACTe Memorial.jpg" along the quay,
"Photographie de haut du mémorial acte.jpg" from the car park, "Mémorial ACTe.jpg" under the canopy at night) and Esri
satellite imagery, which shows the same footprint as OpenStreetMap: a north block, an oval lattice ring round the round
patio, and a narrower south arm.

The footprint and the lattice band are OpenStreetMap's, kept as mapped (outline with the patio cut out; band 11 to
20 m with two openings over the south arm, as OSM gives it, which agrees with the 20 m estimate). The black box behind
the band, to 16 m, is an estimate from the photographs, where the band rises above the roof as a parapet. The
footbridge to Morne Mémoire is left out: it is a bridge, not part of the building. No local frame is needed: every
ring is the mapped one, in [lon, lat].
"""

OUTER = [[-61.534802,16.23253],[-61.534526,16.232609],[-61.534454,16.232351],[-61.534351,16.2323],[-61.534301,16.232269],[-61.534225,16.232214],[-61.53422,16.232233],[-61.534126,16.232161],[-61.534072,16.232087],[-61.534029,16.232013],[-61.534,16.231947],[-61.533974,16.231835],[-61.533966,16.231763],[-61.533964,16.231697],[-61.533972,16.231604],[-61.533985,16.231532],[-61.534018,16.231457],[-61.534054,16.231404],[-61.534087,16.231373],[-61.534122,16.23135],[-61.534173,16.231331],[-61.534043,16.231107],[-61.533997,16.231012],[-61.533947,16.230867],[-61.533931,16.230761],[-61.533932,16.230643],[-61.533946,16.230517],[-61.534117,16.230492],[-61.534371,16.231368],[-61.534422,16.231415],[-61.534463,16.231463],[-61.534502,16.231527],[-61.53454,16.231609],[-61.534561,16.231672],[-61.534802,16.23253]]
PATIO = [[-61.534163,16.231691],[-61.534178,16.231718],[-61.534201,16.231739],[-61.53423,16.231751],[-61.534262,16.231753],[-61.534292,16.231746],[-61.534319,16.23173],[-61.534338,16.231706],[-61.534349,16.231677],[-61.534349,16.231647],[-61.534339,16.231618],[-61.53432,16.231594],[-61.534293,16.231577],[-61.534263,16.231569],[-61.534231,16.231571],[-61.534202,16.231583],[-61.534178,16.231604],[-61.534163,16.231631],[-61.534158,16.231661],[-61.534163,16.231691]]
BAND = [[[-61.534197,16.231381],[-61.534147,16.231402],[-61.534114,16.231429],[-61.534084,16.231464],[-61.534068,16.231494],[-61.53405,16.231535],[-61.534033,16.23159],[-61.534025,16.23166],[-61.534025,16.231732],[-61.534033,16.231832],[-61.534057,16.231927],[-61.534106,16.23205],[-61.534143,16.232118],[-61.534202,16.232185],[-61.534206,16.232144],[-61.534229,16.232145],[-61.534225,16.232214],[-61.53422,16.232233],[-61.534126,16.232161],[-61.534072,16.232087],[-61.534029,16.232013],[-61.534,16.231947],[-61.533992,16.231916],[-61.533974,16.231835],[-61.533966,16.231763],[-61.533965,16.231656],[-61.533985,16.231532],[-61.534018,16.231457],[-61.534054,16.231404],[-61.534087,16.231373],[-61.534122,16.23135],[-61.534173,16.231331],[-61.534059,16.23114],[-61.533997,16.231012],[-61.533963,16.230916],[-61.533947,16.230867],[-61.533931,16.230761],[-61.533932,16.230643],[-61.533946,16.230517],[-61.534117,16.230492],[-61.534371,16.231368],[-61.534422,16.231415],[-61.534463,16.231463],[-61.534502,16.231527],[-61.53454,16.231609],[-61.534561,16.231672],[-61.534802,16.23253],[-61.534526,16.232609],[-61.534454,16.232351],[-61.534301,16.231835],[-61.534338,16.231827],[-61.534539,16.232493],[-61.534715,16.232445],[-61.53448,16.23164],[-61.534443,16.231552],[-61.534407,16.231501],[-61.534345,16.231428],[-61.534288,16.231393],[-61.534262,16.231384],[-61.534231,16.231379],[-61.534197,16.231381]],[[-61.53398,16.230561],[-61.533997,16.230708],[-61.534074,16.230674],[-61.534116,16.230668],[-61.534082,16.230545],[-61.53398,16.230561]],[[-61.534245,16.231113],[-61.534097,16.231109],[-61.534022,16.23091],[-61.534005,16.230813],[-61.534151,16.230774],[-61.534245,16.231113]]]


def draw(h):
    def part(rings, base, top):
        return [rings, base, top, 0, '', None, 0]
    p = [
        # The black box: the whole footprint, the round patio open to the sky.
        part([OUTER, PATIO], 0, 16.0),
        # The lattice crown round the edges and over the south arm, standing above the roof.
        part(BAND, 11.0, 20.0),
    ]
    # Its mark: the lattice band over the black box, the glazed foyer between the two buildings.
    mark = ['###########',
            '#.#.###.#.#',
            '##.#.#.#.##',
            '###########',
            '####...####',
            '####...####']
    # From the water: the long front faces the bay to the west-southwest, so the camera looks east-northeast.
    return {'o': [OUTER, PATIO], 'p': p, 'v': 72, 'g': mark}
