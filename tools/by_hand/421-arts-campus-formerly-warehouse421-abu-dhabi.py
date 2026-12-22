"""421 Arts Campus (formerly Warehouse421), Mina Zayed port, Abu Dhabi.

A 1970s port warehouse converted for the Salama bint Hamdan Al Nahyan Foundation; opened in November 2015, the
conversion designed by Bjarke Ingels Group (BIG), the shed clad in perforated CorTen steel plates. A small new pavilion
with white slatted walls stands on the plaza beside its long south-west side.

Sources: OpenStreetMap way 416220277 ("Warehouse 421", the outline used here: 61.6 by 30.1 m) and way 856489400 (the
pavilion, 20.5 by 18.0 m); the gallery node "421 Arts Campus" sits on the warehouse's south-east corner. The National's
photographs of the opening (2015) show the CorTen gable end with its glazed entrance, the very low-pitched roof, and the
slatted pavilion beside the long wall. No heights are published: the eaves at 9 m, the ridge at 10.5 m and the
pavilion's 8 m are estimated from people in those photographs. The record pin (24.522, 54.38) is rounded and lies
about 700 m north-east, inside the port; the building stands at 24.5176, 54.3706.

Frame: `along` runs north-west down the warehouse's length from its south-east corner, `out` runs square to it, to
the north-east, across its 30 m width.
"""


def draw(h):
    s = h.site(321.1, 24.5172645, 54.3706353)
    shed = [[54.3706353, 24.5172645], [54.3702539, 24.5176975], [54.3704864, 24.5178669],
            [54.3708678, 24.5174339], [54.3706353, 24.5172645]]
    pavilion = [[54.3702111, 24.517413], [54.3700847, 24.517558], [54.3702239, 24.5176584],
                [54.3703502, 24.5175134], [54.3702111, 24.517413]]
    parts = [
        h.part(shed, 0, 10.5, 1.5, 'gabled'),          # the CorTen warehouse, low gable along its length
        h.part(s.box(-1.5, 0, 9, 21), 0, 6, 0, 'flat'),  # entrance canopy on the south-east gable end
        h.part(pavilion, 0, 8, 0, 'flat'),             # slatted pavilion on the plaza
    ]
    return {
        'o': [shed, pavilion],
        'p': parts,
        'v': 321,
        'g': [
            '...........',
            '...........',
            '....###....',
            '###########',
            '###########',
            '###########',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
            '...........',
        ],
    }
