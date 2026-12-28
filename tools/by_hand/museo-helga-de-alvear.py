"""Museo de Arte Contemporaneo Helga de Alvear, Calle Pizarro 10, Caceres: the Casa Grande, a mansion of 1913 restored
by Mansilla + Tunon (open since 2010), and the white concrete building Emilio Tunon added below it (opened 25 February
2021), a stack of three stepped tiers screened by about 500 white columns, the top one an open screen round a terrace.

A low covered wing joins the two, and a rebuilt front at Calle Pizarro gives the street entrance.

The site falls about 12 m from the court behind the Casa Grande to the Camino Llano, so on the street side the new
building is 30 m high (published), with two more floors under the court. The street map is flat: everything here
stands on the court, the side the museum is photographed from, and the floors below it are not drawn.

Sources: plans, the south-west elevation and the section with their scale bars, and photographs (Amores Pictures) on
ArchDaily (936426) and Metalocus; Wikimedia Commons "Vista exterior del Museo de Arte Contemporaneo Helga de Alvear"
(the three tiers from the court); the Spanish Catastro's building parts (parcels 6026812 and 6026813); the IGN's aerial
photograph (PNOA) and lidar surface model. Measured: the plan; the tiers, 5.5, 11 and 18 m above the court (elevation
and section); the Casa Grande, 14 m at its front wings and 17.7 m at its roof (lidar). Estimated: the Casa Grande's
eaves, the covered wing (from the section and the photograph) and the Pizarro front (section). The white-roofed
building on the Casa Grande's other side is another parcel and is left out.

Frame: h.site(131) at the pin: `along` runs south-east with Calle Pizarro, `out` runs south-west down the slope, in
metres.
"""


def draw(h):
    s = h.site(131)
    P = h.part
    r = s.ring

    def slope(pts, base, top, roof, down):
        q = P(r(pts), base, top, roof, 'skillion')
        q[5] = down
        return q
    # Casa Grande: outer walls and the opening of its glazed court
    A, B, C, D = (-30.0, -31.0), (-5.9, -31.0), (-5.9, -3.6), (-32.6, -3.4)
    a, b, c, d = (-26.2, -24.4), (-13.4, -24.4), (-13.4, -12.1), (-26.2, -12.1)
    p = [
        P(r([A, B, C, D]), 0, 15.4),
        slope([A, B, b, a], 15.4, 17.7, 2.3, 41),
        slope([B, C, c, b], 15.4, 17.7, 2.3, 131),
        slope([C, D, d, c], 15.4, 17.7, 2.3, 221),
        slope([D, A, a, d], 15.4, 17.7, 2.3, 311),
        P(s.box(-23.2, -17.2, -22.2, -17.0), 15.4, 17.4, 1.2, 'hipped'),
        P(s.box(-35.6, -27.7, -37.5, -31.0), 0, 14.2),
        P(s.box(-13.0, -5.9, -37.6, -31.0), 0, 14.2),
        P(s.box(-23.0, -15.4, -3.6, -2.6), 0, 5),
        # the front on Calle Pizarro and the hall behind it
        slope([(-6.0, -37.7), (5.1, -38.9), (6.7, -27.3), (-4.2, -25.4)], 0, 15, 2.8, 41),
        P(r([(-4.2, -25.4), (6.7, -27.3), (9.6, -10.7), (-1.3, -10.7)]), 0, 11.5),
        # covered wing: louvred base, closed side along the garden wall, roof slab over the open porch
        P(r([(-1.3, -10.7), (6.0, -10.7), (8.9, 8.5), (1.9, 8.4)]), 0, 4.9),
        P(r([(6.0, -10.7), (9.6, -10.7), (13.2, 8.9), (8.9, 8.5)]), 0, 8.8),
        P(r([(-1.3, -10.7), (9.6, -10.7), (13.2, 8.9), (1.9, 8.4)]), 8.8, 9.8),
        # new building: first tier, second tier
        P(r([(-18.1, 7.6), (13.2, 8.9), (18.6, 40.2), (-12.4, 38.8)]), 0, 5.5),
        P(r([(-10.4, 7.9), (13.2, 8.9), (18.6, 40.2), (-4.9, 39.1)]), 5.5, 11),
    ]
    # third tier: an open screen, drawn as thin walls round the terrace, and the plant room inside
    q = [(-10.4, 7.9), (6.5, 8.5), (9.6, 26.6), (-7.1, 26.0)]
    w = [(-9.7, 8.6), (5.9, 9.2), (8.7, 25.9), (-6.5, 25.3)]
    for i in range(4):
        j = (i + 1) % 4
        p.append(P(r([q[i], q[j], w[j], w[i]]), 11, 18))
    p.append(P(r([(-2.4, 11.6), (5.3, 11.7), (6.9, 22.7), (-0.6, 22.6)]), 11, 13.5))
    return {
        'o': [r([(-35.6, -37.5), (-27.7, -37.5), (-27.7, -31), (-13, -31), (-13, -37.6), (5.1, -38.9), (9.6, -10.7),
                 (18.6, 40.2), (-12.4, 38.8), (-18.1, 7.6), (1.9, 8.4), (-1.3, -10.7), (-2.6, -18.4), (-5.9, -18), C, D, A, (-35.6, -31)])],
        'p': p,
        'v': 95,
        'g': [
            '.#######...',
            '.#.#.#.#...',
            '.#.#.#.#...',
            '.#######...',
            '.#.#.#.###.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
