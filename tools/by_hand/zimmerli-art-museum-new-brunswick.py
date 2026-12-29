"""Zimmerli Art Museum, 71 Hamilton Street, New Brunswick, New Jersey (Rutgers University).

A flat-roofed brown brick museum on the corner of George Street: one low storey with cut corners toward the crossing, a
higher gallery box behind it, a tall gabled hall at the west end, and on Hamilton Street a deep covered entrance at the head
of broad steps, one side of it a slanting wall. Voorhees Hall, which it adjoins on the south, is another building of the
university and is not drawn.
Rutgers enlarged its art gallery into this museum in 1983 (museum's own site; no source seen names the architect).
Sources: the 2014 laser survey of New Jersey (USGS 3DEP): every height and wall line, above the Hamilton Street pavement at
the steps (15.1 m above sea; George Street lies about 1.5 m lower). OpenStreetMap way 251382381 agrees with it to about half
a metre. Esri aerial. Photographs of the entrance (museum's own site, Storymaps, Alamy, World Orgs, Dreamstime).
Measured: low storey 5.5, gallery box 7.9, hall ridge 12.6 with eaves 7.6, tower 9.6, entrance roof 5.5, the low corner beside
it 3.0, landing 1.1, inner floor 1.8.
Estimated: the underside of the entrance roof (4.1) and how deep the entrance goes (8 m), from the photographs.
Left out: roof machinery and ducts, the planted court beside the entrance, lettering, posters, railings.

`along` runs from the west end toward Hamilton Street (bearing 158); `out` runs away from George Street.
"""


def draw(h):
    B = 158
    s = h.site(B, 40.50002, -74.445998)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def poly(pts, top, base=0):
        p.append(h.part(s.ring(pts), base, top))

    # low storey round the gallery box, with its cut corners
    low = [(-13.9, -45.5), (13.8, -45.5), (15.2, -44.2), (24.3, -44.2), (32, -35.2), (35.2, -35), (36.4, -33.6), (36.3, -15.4), (27.2, -6),
           (26, -6), (26, -.3), (20.2, -.3), (20.2, 7.8), (5.3, 7.8), (5.3, -4.5), (10, -4.5), (10, -39.5), (-13.9, -39.5)]
    poly(low, 5.5)
    box(-13.9, 10, -39.5, -8.2, 7.9)
    box(-13.9, 10, -8.2, -4.5, 7)
    # west side: low rooms, gabled hall
    box(-25.8, -13.9, -32.2, -22.8, 7.3)
    box(-45.4, -40.3, -19.8, -4, 7.3)
    q = h.part(s.box(-40.3, -14.6, -22.8, -3.6), 0, 12.6, 5, 'gabled')
    q[5] = (B + 90) % 360
    p.append(q)
    box(-40.3, -13.9, -3.6, 2.4, 7.3)
    box(-13.9, -5.1, -4.5, 2.4, 7.3)
    box(-13.9, -5.1, 2.4, 7.6, 2.7)
    box(-5.1, 5.3, -4.5, 7.8, 9.6)
    # entrance: roof over the slanting wall, side walls, floor and steps, the low corner beside it
    poly([(26, -6), (34, -6), (34, 3.3), (33.4, 3.3), (29.4, -.3), (26, -.3)], 5.5, 4.1)
    box(26, 34, -6, -5.6, 4.1)
    box(26, 29.4, -.7, -.3, 4.1)
    poly([(29.4, -.7), (34, 3.3), (33.4, 3.3), (29.4, -.3)], 4.1)
    poly([(26, -5.6), (31.5, -5.6), (31.5, 1.1), (29.4, -.7), (26, -.7)], 1.8)
    poly([(31.5, -5.6), (37.3, -5.6), (37.3, 3.3), (34, 3.3), (31.5, 1.1)], 1.1)
    box(37.3, 38.5, -5.6, 3.3, .55)
    poly([(27.2, -6), (36.3, -15.4), (36.5, -6)], 3)
    o = low[:8] + [(36.5, -6), (38.5, -5.6), (38.5, 3.3), (33.4, 3.3), (29.4, -.3), (20.2, -.3), (20.2, 7.8), (-5.1, 7.8), (-13.9, 7.6), (-13.9, 2.4), (-40.3, 2.4),
         (-40.3, -4), (-45.4, -4), (-45.4, -19.8), (-40.3, -19.8), (-40.3, -22.8), (-25.8, -22.8), (-25.8, -32.2), (-13.9, -32.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 325, 'g': [
        '###########',
        '###########',
        '###########',
        '#.......###',
        '##......###',
        '#.#.....###',
        '###########',
        '.#########.',
        '###########']}
