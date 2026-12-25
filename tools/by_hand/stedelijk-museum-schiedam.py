"""Stedelijk Museum Schiedam: the former Sint Jacobs Gasthuis, Hoogstraat 112, Schiedam.

Neoclassical hospital complex by Jan Giudici, designed 1787 on the site of the medieval gasthuis; the museum has been
in it since 1940 (Rijksmonument 33144). Its register entry gives the plan: a church on a cross plan with a portico of
Corinthian columns carrying a pediment, and two side wings that come forward to the street to make a forecourt, each
ending in a two-storey corner pavilion with a hipped roof and chimney. A wooden bell turret with a small dome and
cross stands on the church roof.

Sources: OpenStreetMap building way 274173979 (BAG footprint, start_date 1789), whose outline is used as it is; the
monument register description; a Commons photograph taken from the Hoogstraat ("33144 Sint-Jacobsgasthuis (Stedelijk
Museum).jpg"), which shows the forecourt, fence, portico, turret and both pavilions. No heights are published: every
height here is estimated from that photograph (door about 3 m): pavilion eaves 10.5 m, ridge 15.5 m; church eaves
11.5 m, ridge 15.5 m; bell turret cross about 23 m; low wings and the church's side ranges 6 to 13 m.

Frame: h.site(151) at the pin. `along` runs SSE with the Hoogstraat front (46 m, along -26 to 20); `out` runs WSW
toward the Hoogstraat: the street front of the pavilions is at out 25, the church front and portico at out 4.5 to 7,
the rear of the church at out -14.5. The pin sits inside the church's side range.
"""


def draw(h):
    s = h.site(151, 51.9159899, 4.3981016)
    P = h.part

    # OSM / BAG outline of the whole complex (way 274173979), simplified to its corners
    o = s.ring([(-25.9, 16.7), (-25.2, -5.7), (-15.9, -5.6), (-11.4, -4.3), (-11.4, -11.9), (-9.0, -14.5), (3.4, -14.5),
                (3.4, -11.8), (5.8, -11.8), (5.7, -4.0), (10.5, -4.1), (10.5, -5.8), (19.9, -5.8), (20.2, 12.7),
                (20.5, 25.3), (3.9, 25.3), (3.9, 18.9), (10.3, 18.1), (10.5, 4.7), (3.8, 4.6), (3.8, 6.2), (2.4, 6.2),
                (2.4, 4.8), (-8.1, 4.6), (-8.1, 6.0), (-9.5, 6.0), (-9.5, 4.4), (-16.0, 4.4), (-16.0, 17.8),
                (-10.5, 17.8), (-9.6, 25.4), (-26.2, 25.5), (-26.9, 17.0)])

    p = []
    # corner pavilions on the Hoogstraat: two storeys, hipped roofs, a chimney on each
    p.append(P(s.box(-26.2, -9.8, 17.6, 25.5), 0, 15.5, 5, 'hipped'))
    p.append(P(s.box(3.9, 20.5, 18.2, 25.3), 0, 15.5, 5, 'hipped'))
    p.append(P(s.box(-18.8, -17.4, 21.0, 22.4), 14, 18))
    p.append(P(s.box(11.5, 12.9, 21.0, 22.4), 14, 18))
    # low side wings along the forecourt
    p.append(P(s.box(-25.9, -16.0, 4.4, 17.6), 0, 9.5, 3.5, 'hipped'))
    p.append(P(s.box(10.5, 20.3, 4.7, 18.2), 0, 9.5, 3.5, 'hipped'))
    # the church's side ranges (the arms of the cross plan), on either side of the nave
    p.append(P(s.box(-25.5, -9.5, -5.7, 4.5), 0, 13, 4, 'hipped'))
    p.append(P(s.box(3.6, 19.9, -5.8, 4.6), 0, 13, 4, 'hipped'))
    # nave running back from the portico, gable to the forecourt
    p.append(P(s.box(-9.5, 3.6, -14.5, 4.6), 0, 15.5, 4, 'gabled'))
    p.append(P(s.box(-11.4, 5.8, -12.0, -4.0), 0, 10, 3, 'hipped'))
    # portico: four Corinthian columns, entablature and pediment (ridge across the short way)
    for a in (-8.2, -4.6, -1.1, 2.5):
        p.append(P(s.circle(a, 6.2, 0.45, 12), 0, 10.2))
    p.append(P(s.box(-9.5, 3.6, 4.5, 7.0), 10.2, 15.0, 3.5, 'gabled'))
    p[-1][6] = 1
    # bell turret on the nave: square lantern, little dome, spire and cross
    p.append(P(s.box(-4.3, -1.7, -1.8, 0.8), 13.5, 18.3))
    p.append(P(s.circle(-3.0, -0.5, 1.4, 16), 18.3, 19.8, 1.5, 'dome'))
    p.append(P(s.circle(-3.0, -0.5, 0.3, 8), 19.8, 23, 3.0, 'cone'))

    g = ['.....#.....',
         '....###....',
         '....###....',
         '##..###..##',
         '###.###.###',
         '##.#####.##',
         '##.......##',
         '##.#.#.#.##',
         '##.#.#.#.##',
         '##.#.#.#.##',
         '###########']
    return {'o': [o], 'p': p, 'v': 61, 'g': g}
