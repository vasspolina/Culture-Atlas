"""Museo Provincial Emilio Bacardí Moreau, Pío Rosado (Carnicería) 552, corner of Aguilera, Santiago de Cuba
(Carlos Segrera Fernández; built 1922 to 1927; neoclassical).

From photographs on Wikimedia Commons: the 1950s postcard "Santiago - Museo Municipal Emilio Bacardi.jpg" and
"Museo Municipal Emilio Bacardi Moreau, Santiago de Cuba 06.jpg" (both from the corner of Pío Rosado and Aguilera),
and "Museo Emilio Bacardi - Santiago de Cuba - 01.jpg" (the front from the steps). They show a temple front facing
east onto Pío Rosado: a podium about one storey high with basement windows along Aguilera, a broad flight of steps
up to a recessed porch of six Corinthian columns (one, two, two, one) between two solid corner blocks, an entablature
lettered with the museum's name, and over it an attic with balustrades, corner pedestals and a raised middle block
with the city's arms. The long north side on Aguilera has eleven pilastered bays under the same cornice and a plain
parapet. The footprint is OpenStreetMap's (way 39075239, about 22 m by 48 m), which matches the photographs and
sits on the pin. No dimensions are published: the heights are estimated from people in the photographs (podium
about 3 m, columns about 6.5 m, cornice about 11 m above the street, the raised attic about 14.5 m); porch depth,
column spacing and the stair's depth are estimates.

`along` runs south along the Pío Rosado front from its north corner on Aguilera; `out` runs west, into the
building, from the front wall (out = 0) to the back (out = 47 to 49).
"""


def draw(h):
    o = [[-75.8276336, 20.0213975], [-75.8280852, 20.0214323], [-75.8280823, 20.0216343], [-75.827613, 20.0215923],
         [-75.8276336, 20.0213975]]
    s = h.site(185.6, 20.0215923, -75.827613)
    part = h.part
    W = 21.7                                  # the front's width
    back_n, back_s = (0.1, 49.3), (22.5, 47.4)  # the back corners, as mapped
    porch = 4.5                               # depth of the recessed porch
    pod, eave = 3.0, 11.0                     # podium top (porch floor) and cornice
    p = []
    # The podium under everything.
    p.append(part([o[0], o[1], o[2], o[3], o[0]], 0, pod))
    # The galleries behind the porch, up to the cornice.
    p.append(part(s.ring([(0, porch), (W, porch), back_s, back_n]), pod, eave))
    # The solid corner blocks either side of the porch.
    p.append(part(s.box(0, 3.6, 0, porch), pod, eave))
    p.append(part(s.box(W - 3.6, W, 0, porch), pod, eave))
    # Six columns in the porch: one, a pair, a pair, one.
    for a in (4.9, 8.0, 9.3, 12.4, 13.7, 16.8):
        p.append(part(s.circle(a, 0.8, 0.5, 12), pod, 9.6))
    # The lettered entablature over the porch.
    p.append(part(s.box(3.6, W - 3.6, 0, porch), 9.6, eave))
    # The cornice, standing out a little all round.
    p.append(part(s.ring([(-0.5, -0.5), (W + 0.5, -0.5), (back_s[0] + 0.5, back_s[1] + 0.5), (back_n[0] - 0.5, back_n[1] + 0.5)]),
                  eave - 0.6, eave))
    # The attic over the front: balustrades, corner pedestals, the raised middle block with the arms and its top step.
    p.append(part(s.box(0, W, 0.4, 1.2), eave, 12.2))
    p.append(part(s.box(0, 2.6, 0, 2.6), eave, 12.8))
    p.append(part(s.box(W - 2.6, W, 0, 2.6), eave, 12.8))
    p.append(part(s.box(7.0, W - 7.0, 0.3, 4.0), eave, 13.7))
    p.append(part(s.box(9.0, W - 9.0, 0.6, 3.2), 13.7, 14.5))
    # The plain parapet along the sides and the back.
    p.append(part(s.ring([(0, 2.6), (0.6, 2.6), (0.7, back_n[1] - 0.6), (0.1, back_n[1])]), eave, 11.8))
    p.append(part(s.ring([(W - 0.6, 2.6), (W, 2.6), (back_s[0], back_s[1]), (back_s[0] - 0.6, back_s[1] - 0.6)]), eave, 11.8))
    p.append(part(s.ring([(back_n[0], back_n[1] - 0.6), (back_s[0], back_s[1] - 0.6), back_s, back_n]), eave, 11.8))
    # The flight of steps down to Pío Rosado, and the low walls with lamp pedestals either side of it.
    for i, (d, z) in enumerate(((-6.0, 0.75), (-4.5, 1.5), (-3.0, 2.25), (-1.5, pod))):
        p.append(part(s.box(3.2, W - 3.2, d, 0), 0, z))
    p.append(part(s.box(1.6, 3.2, -6.0, 0), 0, 1.6))
    p.append(part(s.box(W - 3.2, W - 1.6, -6.0, 0), 0, 1.6))
    # Its mark: the temple front, attic block over the cornice, six columns, podium and steps.
    mark = ['....###....',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###########',
            '.#########.',
            '###########']
    # Seen from the corner of Pío Rosado and Aguilera, as in the photographs: the front and the long north side.
    return {'o': [o], 'p': p, 'v': 245, 'g': mark}
