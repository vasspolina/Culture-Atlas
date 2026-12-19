"""Triennale Milano: the Palazzo dell'Arte, Viale Emilio Alemagna 6, in the Parco Sempione (Giovanni Muzio, 1931-33).

A long brick hall on the axis northwest to southeast, closed at the southeast end by a large semicircular apse. Two stone
bodies stand on its cross axis: the entrance portal on Viale Alemagna (southwest), a giant frame with one great arch and
two smaller ones below, and on the park side (northeast) a U-shaped arcade of rose granite round a lawn, with a terrace
on top and the tallest block of the palace rising behind it.

Sources: OpenStreetMap's building (relation 7828254, one flat 20 m) and its arcade (relation 18237421, 10 m) for the
footprint; Muzio's plan of the ground floor and the longitudinal and cross sections on Wikimedia Commons ("Milano Palazzo
dell'Arte pianta piano terreno.svg", "... sezione longtudinale.svg", "... sezione trasversale.svg", each with a scale
bar); Esri World Imagery of the roofs; photographs of the portal ("Triennale Palazzo dell'Arte.jpg", "Facciata Palazzo
dell'Arte, Triennale.jpg") and of the park front ("Giardino della Triennale.JPG", "Triennale Milano fronte parco.jpg").
The plan dimensions come from the OpenStreetMap outline, which the plan confirms (136 m long with the apse, 49 m wide,
apse radius 23.4 m, portal 19 m wide and 17 m deep, arcade arms 19 m long). The heights are measured off the sections
against their scale bars: the side aisles about 14.5 m, the apse 14.7 m, the hall between them 16 m, the portal 17 m,
the stage tower beside the apse 19.3 m, the park block 18 m, the arcade 7.5 to 8 m; the glazed restaurant on the park
block's roof (to about 20.8 m) is estimated from the photographs. The sawtooth skylights are left out.

`along` runs down the hall from the northwest end towards the apse (bearing 137); `out` runs square to it, positive to
the southwest, from the record's pin, which is the "Triennale" bus stop on Viale Molière: the portal's front is at
out = -64.7, the main facade on Viale Alemagna at out = -84, the park side at out = -133.
"""
import math


def draw(h):
    s = h.site(137.2, 45.471593, 9.173092)
    part = h.part
    p = []
    # The hall: two aisles and a higher middle, from the northwest end to where the apse begins.
    p.append(part(s.box(-78.8, 29.0, -84.0, -95.5), 0, 14.5))                  # aisle on Viale Alemagna
    p.append(part(s.box(-78.8, 29.0, -95.5, -121.0), 0, 16.0))                 # the middle, under the skylights
    p.append(part(s.box(-79.0, -46.6, -121.0, -133.0), 0, 14.5))               # aisle on the park, northwest of the block
    p.append(part(s.box(-2.9, 29.0, -121.0, -133.0), 0, 14.5))                 # and southeast of it
    # The apse: a half ring round an open court, and the stage's solid core inside it.
    ca, co = 29.0, -109.3
    p.append(part(s.arc(ca, co, 14.0, 23.4, -90, 90), 0, 14.7))
    p.append(part(s.arc(ca, co, 0.01, 7.0, -90, 90, 12), 0, 15.9))
    # The theatre's stage tower, where the hall meets the apse.
    p.append(part(s.box(19.0, 35.0, -97.0, -121.0), 0, 19.3))
    # The block on the park side, set back behind the arcade's terrace, and the glazed restaurant on its roof.
    p.append(part(s.box(-46.0, -3.0, -103.0, -126.0), 0, 18.0))
    p.append(part(s.box(-38.0, -10.0, -109.0, -124.0), 18.0, 20.8))
    # The arcade: its back range along the block and two arms reaching into the park, a terrace on top.
    p.append(part(s.box(-46.6, -2.9, -126.0, -133.6), 0, 8.0))
    p.append(part(s.box(-46.6, -41.0, -133.6, -152.4), 0, 8.0))
    p.append(part(s.box(-8.3, -2.8, -133.6, -152.2), 0, 8.0))
    # The portal on Viale Alemagna.
    p.append(part(s.box(-34.3, -15.5, -64.7, -84.0), 0, 17.0))
    # The northwest end: the round stair tower and the small stair bay beside it.
    p.append(part(s.circle(-81.4, -91.2, 2.8, 16), 0, 15.0, 1.4, 'cone'))
    p.append(part(s.box(-82.7, -78.8, -107.6, -115.0), 0, 12.0))
    # The ground it covers: the hall with its apse, the portal and the arcade's arms.
    ring = [(-78.8, -84.0), (-34.3, -84.0), (-34.3, -64.7), (-15.5, -64.7), (-15.5, -84.0), (29.0, -84.0)]
    for i in range(25):
        t = math.radians(-90 + 180 * i / 24)
        ring.append((ca + 23.4 * math.cos(t), co + 23.4 * math.sin(t)))
    ring += [(29.0, -133.0), (-2.8, -133.0), (-2.8, -152.2), (-8.3, -152.2), (-8.3, -133.6), (-41.0, -133.6),
             (-41.0, -152.4), (-46.6, -152.4), (-46.6, -133.0), (-79.0, -133.0)]
    o = s.ring(ring)
    # Its mark: the portal on Viale Alemagna, a stone frame with one great arch and a smaller arch each side below.
    mark = ['###########',
            '#.##...##.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '###.....###',
            '#.#.....#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The camera looks northeast across Viale Alemagna at the portal.
    return {'o': [o], 'p': p, 'v': 47, 'g': mark}
