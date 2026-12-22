"""Es Baluard Museu d'Art Contemporani de Palma, Placa de la Porta de Santa Catalina 10, Palma (Lluis and Jaume
Garcia-Ruiz, Vicente Tomas and Angel Sanchez-Cantalejo; opened 30 January 2004), built into the Bastio de Sant Pere,
a bastion of Palma's Renaissance walls whose arrowhead points south-west over the Passeig Maritim.

The museum is the bastion: its three storeys (5,027 m2, 2,500 m2 of galleries, museum and Wikipedia figures) fill the
earthwork behind the old walls and come up through the bastion's flat top as one long concrete wing laid along the
north-west wall. On top, the wing's single glazed storey under a deep concrete band faces a paved central courtyard;
the rest of the top is terraces and wall walks (the lateral terrace over the 1640s cistern, the Aljub) running out to
the point over the bay. So the model is the bastion as a solid platform with the wing standing on it.

Sources: OpenStreetMap way 23267466 "Bastio de Sant Pere" (no heights) and way 126968888 "Es Baluard" (the wing and
part of the courtyard, no heights); the Esri World Imagery aerial, which shows the wing (a glazed roof strip beside a
concrete one), the walled planted patio at its south-west end, and a wall walk planted with cypresses along the
north-west face, about 9 m outside OpenStreetMap's edge there, which is moved out to it here. Photographs seen
(Wikimedia Commons, Category:Es Baluard): "Es Baluard Palma de Mallorca 02/03/04" (the wing's courtyard face),
"Majorque Palma Bastio Sant Pere Es Baluard Musee - panoramio" (the south face of the bastion from the east wall
walk, people at its foot), "Es Baluard 01", "Es Baluard Museu", "Esbaluard" (the entrance court and gate),
"Es Baluard's Terrace" (the top looking to the cathedral). No heights are published. Estimated: the bastion's walls
rise about 10.5 m above the ground outside (counting against the people at the foot of the south face); the wing
stands about 6.5 m above the courtyard (a storey of glass about 3.5 m and the concrete band, in the courtyard
photographs); the patio walls about 3 m; the parapets 1 m. The real ground rises toward the old town to the
north-east, where the top of the bastion meets the street; the model stands it all on the sea-side level. The sunken
palm patio beside the courtyard and the ramps are not drawn.

Frame: h.site(40) at the pin: `along` runs north-east with the wing and the north-west wall, `out` runs south-east
across it, in metres.
"""

import math

TOP = 10.5          # the bastion's flat top above the ground outside
WING = TOP + 6.5    # the wing's roof

# The bastion's top, (along, out): the north-west face moved out to the aerial's wall walk, the rest from
# OpenStreetMap's way 23267466 (the south face, the east flank and the gorge toward the Porta de Santa Catalina).
BASTION = [(68.0, -31.0), (-63.0, -21.0), (-67.2, -14.5), (-40.9, 56.8), (-22.8, 52.7), (-19.8, 64.4), (-17.9, 71.8),
           (16.8, 47.5), (39.3, 35.2), (54.4, 26.9), (82.7, 24.7), (81.5, 13.9), (39.4, 26.1), (37.5, 16.4),
           (36.0, 11.6), (72.4, 2.8), (65.8, -23.1)]


def strip(s, a0, o0, a1, o1, w):
    """A wall w thick along the line from (a0, o0) to (a1, o1), on the side the bastion lies when the ring runs as BASTION does."""
    da, do = a1 - a0, o1 - o0
    n = math.hypot(da, do)
    na, no = do / n * w, -da / n * w
    return s.ring([(a0, o0), (a1, o1), (a1 + na, o1 + no), (a0 + na, o0 + no)])


def draw(h):
    s = h.site(40)
    part = h.part
    p = []
    base = s.ring(BASTION)
    # The bastion: walls and earthwork, the museum's lower storeys inside.
    p.append(part(base, 0, TOP))
    # Parapets along the outer faces: the north-west face, the point and the south face to the east flank.
    for (a0, o0), (a1, o1) in zip(BASTION[0:7], BASTION[1:8]):
        p.append(part(strip(s, a0, o0, a1, o1, 0.8), TOP, TOP + 1.0))
    # The wing on the north-west side: one storey of glass under a deep concrete band above the courtyard.
    p.append(part(s.box(-14.0, 63.0, -19.0, 7.0), TOP, WING))
    # Its north-east head over the entrance, a little higher where the stair and skylights come up.
    p.append(part(s.box(54.0, 63.0, -17.0, 2.0), WING, WING + 1.5))
    # The walled patio at the wing's south-west end, open to the sky, planted.
    a0, a1, o0, o1, w = -48.5, -14.0, -12.7, 1.2, 1.2
    for box in ((a0, a0 + w, o0, o1), (a0 + w, a1, o0, o0 + w), (a0 + w, a1, o1 - w, o1)):
        p.append(part(s.box(*box), TOP, TOP + 3.0))
    # Its mark: the battered stone wall of the bastion with the long concrete wing along its top.
    mark = ['...........',
            '..#######..',
            '..#.....#..',
            '..#######..',
            '.#########.',
            '.#########.',
            '###########',
            '###########']
    # Seen from the west-south-west, across the Riera from the Passeig de Mallorca: the point, the north-west face, the wing on top.
    return {'o': [base], 'p': p, 'v': 70, 'g': mark}
