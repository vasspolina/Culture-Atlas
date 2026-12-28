"""KIT, Kunst im Tunnel, Mannesmannufer 1b, Düsseldorf: the pavilion on the Rhine promenade that is the way down to the
exhibition space, which lies out of sight in the gap between the two tubes of the riverside road tunnel.

The architects Fritschi, Stahl and Baum were commissioned in 2006 to turn the gap into an exhibition space; the glass
pavilion is its visible entrance and houses the café (kunst-im-tunnel.de/en/ueber-kit). Only the pavilion is drawn: a
flat roof slab on a dark solid wall along the city side, glazed at the south end and towards the river, with a square
louvred box for the plant on the roof at the north end.

Measured on North Rhine-Westphalia's state aerial, open building model and 0.5 m surface heights: the roof 36.8 x 8.6 m
at 4.4 m, the box 10 x 5.3 m with its top at 7.9 m. OpenStreetMap has no outline of it. Estimated from the photograph:
how far the glass stands back under the roof, and the thickness of the slab.
Photograph: visitduesseldorf.de, from above on the city side (south-east), and the aerial.

`along` runs north with the promenade (bearing 25.1), `out` runs east, to the city; the pin is on the pavilion.
"""


def draw(h):
    s = h.site(25.1, 51.219896, 6.76675)
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    box(-18.4, 18.2, 3.6, 4.2, 0, 3.7)        # the wall to the city
    box(-15.4, 18.2, -3.6, 3.6, 0, 3.7)       # the glazed room, set back under the roof
    box(-18.6, 18.2, -4.4, 4.2, 3.7, 4.4)     # the roof slab
    box(7.2, 17.2, -1.3, 4.0, 4.4, 7.9)       # the plant box

    # The mark: the long low pavilion with its box.
    mark = ['......#####',
            '......#####',
            '......#####',
            '......#####',
            '###########',
            '#..########',
            '#..########',
            '#..########']
    return {'o': [s.box(-18.6, 18.2, -4.4, 4.2)], 'p': p, 'v': 335, 'g': mark}
