"""Chazen Museum of Art, 750 University Avenue, University of Wisconsin-Madison: the building of October 2011 by Machado and
Silvetti Associates (chazen.wisc.edu), with its bridge over East Campus Mall.

A long stone-faced upper floor carried over a recessed ground floor and across the street, with rows of tall roof lanterns.

Not drawn: the older half of the museum west of the bridge, the Conrad A. Elvehjem Building (Harry Weese, 1970), which the
museum shares with the university's Kohler Art Library and its Department of Art History. The bridge ends at its wall.

Measured, from the USGS laser scan of 2017 (WI_DaneCo_2017), in metres above the paving at the entrance (the ground falls 1.3 to
the north-east): top of the stone 14.1, lanterns 19.0 and the wells between them, low parts on the north and east 7.0.
Outlines from OpenStreetMap (way 295708135 and its parts), which the scan confirms within 1 m; the aerial leans and was not used.
Estimated from photographs: underside of the upper floor and bridge 7.0, the glass box at the north-west corner from 3.0,
and the place of the wall that carries the bridge. Left out: the two bay windows, letters, hedges, benches.

`along` runs east along University Avenue (bearing 91), `out` runs south.
"""


def draw(h):
    s = h.site(91.1, 43.0739, -89.3988)
    part, box, ring = h.part, s.box, s.ring
    U, T, L = 7.0, 14.1, 19.0
    W, E, N, S = -8.9, 32.5, -25.3, 26.6
    p = [
        part(box(W, E, N, S), U, T),
        part(box(-30.4, W, 11.1, S), U, T),               # the bridge
        part(box(-26, -25, 12, S - .4), 0, U),            # and the wall it stands on
        # The recessed ground floor, and the low parts that come out from under the stone.
        part(ring([(-7.6, -23.7), (1.7, -23.7), (1.7, -27.8), (28.9, -27.8), (28.9, -13.8), (35, -13.8), (35, -1.4), (E, -1.4),
                   (E, 13.2), (30.6, 13.2), (30.6, 24.9), (.2, 24.9), (.2, 15.8), (-6.4, 15.8), (-6.4, -7.2), (-7.6, -7.2)]), 0, U),
        part(box(-9.7, -7.6, -23.7, -7.2), 3, U),
    ]
    # The lanterns: three north-south strips, joined between wells sunk to the roof.
    lo, hi, w = -21.8, 16.6, 1.5
    wells = (-16.5, -9.6, -2.8, 4.2, 11)
    p += [part(box(-1.2, 9.3, lo, hi), T, L), part(box(14.1, 24.3, lo, hi), T, L)]
    for a0, a1, cut in ((-7, -1.2, wells), (9.3, 14.1, wells[1:4]), (24.3, 30.8, wells)):
        o = lo
        for c in cut:
            p.append(part(box(a0, a1, o, c - w), T, L))
            o = c + w
        p.append(part(box(a0, a1, o, hi), T, L))
    p.append(part(box(-7.6, 30.2, 19.1, 23.4), T, L))
    outline = ring([(-30.4, 11.1), (W, 11.1), (W, -7.2), (-9.7, -7.2), (-9.7, -23.7), (W, -23.7), (W, N), (1.7, N), (1.7, -27.8), (28.9, -27.8),
                    (28.9, N), (E, N), (E, -13.8), (35, -13.8), (35, -1.4), (E, -1.4), (E, S), (-30.4, S)])
    # The long stone floor over the street, the lanterns on it.
    mark = ['...........',
            '....######.',
            '....######.',
            '###########',
            '###########',
            '###########',
            '#....#####.',
            '#....#####.',
            '#....#####.']
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
