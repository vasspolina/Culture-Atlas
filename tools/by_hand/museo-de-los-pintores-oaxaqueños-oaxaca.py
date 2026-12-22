"""Museo de los Pintores Oaxaqueños (MUPO), Avenida Independencia 607 at García Vigil, Oaxaca de Juárez.

The former Colegio de las Doncellas de Nuestra Señora de la Presentación, opened 26 January 1686 (Spanish Wikipedia),
later the first Museo Regional de Oaxaca; a state art museum since 2003/04. A two-storey block of green cantera
ashlar with a flat roof behind a plain stone parapet, thick pilasters at the corners and between the bays, and one
arched portal on Independencia that leads to an arcaded patio (Spanish Wikipedia: portico, patio with square columns,
a stair to the upper floor).

Sources: OpenStreetMap relation 19484700 ("Museo de los Pintores Oaxaqueños (MUPO)", outer way 1423693533, patio
inner way 1423693532), which gives the footprint, about 24.8 m on Independencia by about 46 m on García Vigil, and
the 7 by 11 m patio; Wikimedia Commons photographs of the Independencia front ("Fachada del Museo de los Pintores
Oaxaqueños.jpg", "SanJuandeDiosOaxaca17.JPG") and two gallery interiors. No heights are published: the 10.4 m roof,
the 11.2 m parapet and the 11.8 m pilasters are estimates from the photographs (a portal about 3.6 m high, two storeys
of about 5 m). The rear block's height (10 m) and its lack of a second patio are assumptions: no photograph of it was
seen.

Frame: origin at the corner of Independencia and García Vigil; `along` runs west along the Independencia front,
`out` runs north into the block, up García Vigil.
"""


def draw(h):
    s = h.site(280.9, 17.0621655, -96.7255908)
    P = h.part
    p = []
    top, par, pil = 10.4, 11.2, 11.8
    # wings around the patio (patio: along 8.6..15.8, out 10.8..21.9)
    p.append(P(s.box(0, 24.8, 0, 10.8), 0, top))                  # Independencia wing, with the portal
    p.append(P(s.box(0, 8.6, 10.8, 21.9), 0, top))                # García Vigil wing
    p.append(P(s.box(15.8, 24.8, 10.8, 21.9), 0, top))            # west wing
    p.append(P(s.ring([(0, 21.9), (24.8, 21.9), (24.6, 47.3), (-0.2, 45.6)]), 0, 10.0))   # rear block
    # stone parapet along the two street fronts
    p.append(P(s.box(0, 24.8, 0, 0.6), top, par))
    p.append(P(s.box(0, 0.6, 0, 45.6), top, par))
    # pilasters on the Independencia front (corners and between bays, as photographed)
    for a0, a1 in [(0, 1.8), (6.0, 7.6), (17.4, 19.0), (23.2, 24.8)]:
        p.append(P(s.box(a0, a1, -0.5, 1.2), 0, pil))
    # pilasters on García Vigil
    for o0, o1 in [(10.0, 11.6), (21.2, 22.8), (33.5, 35.1), (44.0, 45.6)]:
        p.append(P(s.box(-0.5, 1.2, o0, o1), 0, pil))
    o = [s.ring([(0, 0), (24.8, 0), (24.8, 13.9), (24.6, 47.3), (-0.2, 45.6)])]
    g = ['...........',
         '###########',
         '#.#.....#.#',
         '#.#.#.#.#.#',
         '#.#.....#.#',
         '###########',
         '#.#.....#.#',
         '#.#.###.#.#',
         '#.#.#.#.#.#',
         '###.#.#.###',
         '###########']
    return {'o': o, 'p': p, 'v': 340, 'g': g}
