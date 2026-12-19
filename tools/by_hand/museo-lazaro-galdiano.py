"""Museo Lázaro Galdiano, the Parque Florido villa, Calle de Serrano 122, Madrid (José Urioste y Velada, 1903-1908,
for José Lázaro Galdiano; works carried on by Joaquín Kramer and Francisco Borrás; a museum since 1951, reformed 2001-2004).

From photographs on Wikimedia Commons ("Museo Lázaro Galdiano (Madrid) 01.jpg", from the Serrano gate; "... 03.jpg", the
corner tower from the garden; "... 05.jpg", captioned as the east facade with its loggia; "Museo Lázaro Galdiano.jpg"
and "Edificio Museo Lázaro Galdiano.jpg", the garden front with its terrace; "Parque Florido.jpg", the garden), an Esri
aerial view, and OpenStreetMap's footprint of the villa (way 320433177, building=public, 5 levels, flat roof), which is
right and is kept: a block of 27.7 by 22.9 m, a square tower of 9.3 m at the north-west corner standing 5.2 m out
towards Serrano and 1.6 m out over the garden, and the loggia of 8.7 by 9.4 m on the east side.
What the photographs show: a stone ground storey, three floors of brick with stone dressings, a heavy cornice under a
balustraded parapet and a flat roof; the tower rises one storey higher, with arched windows under its own cornice and
finials; on the north (garden) front a terrace on the ground storey runs from the tower to a curved stair; on the
east a one-storey loggia with arched doors and a balustraded terrace on top; a small glazed box on the roof beside the
tower (from the 2001-2004 reform). No heights are published: the ground storey 4.8 m, the main cornice 19 m, the
parapet 20.2 m, the tower 24.5 m, the loggia 7.2 m and the roof box 22 m are estimates from the photographs,
counting storeys against the doors. The north terrace (1.6 m deep, flush with the tower) is added from the photographs;
OpenStreetMap leaves it out.
`along` runs east, from the Serrano side (west) towards Calle de Claudio Coello; `out` runs south, from the garden front
(out = -6.8) to the south front (out = 16.1). The building stands where the pin is.
"""


def draw(h):
    s = h.site(93)
    part = h.part
    p = []
    a0, a1, o0, o1 = -14.4, 13.3, -6.8, 16.1      # the main block, as mapped
    ta0, ta1, to0, to1 = -19.6, -10.3, -8.4, 0.9  # the tower, as mapped

    # The main block: walls to the cornice, the cornice standing out, a flat roof behind a balustraded parapet.
    p.append(part(s.box(a0, a1, o0, o1), 0, 18.2))
    p.append(part(s.box(a0 - 0.7, a1 + 0.7, o0 - 0.7, o1 + 0.7), 18.2, 19.0))
    t = 0.4
    for box in ((a0, a1, o0, o0 + t), (a0, a1, o1 - t, o1), (a0, a0 + t, o0, o1), (a1 - t, a1, o0, o1)):
        p.append(part(s.box(*box), 19.0, 20.2))

    # The garden terrace on the north front: the stone ground storey carried forward to the tower's face, with its
    # balustrade, and the curved stair down to the garden at its east end.
    p.append(part(s.box(ta1, a1, to0, o0), 0, 4.8))
    p.append(part(s.box(ta1, a1, to0, to0 + 0.3), 4.8, 5.8))
    p.append(part(s.box(a1 - 0.3, a1, to0, o0), 4.8, 5.8))
    p.append(part(s.box(a1, a1 + 2.6, to0 - 0.6, o0 + 0.4), 0, 2.4))

    # The tower: one storey above the main cornice, arched windows under its own cornice, a parapet with finials.
    p.append(part(s.box(ta0, ta1, to0, to1), 0, 18.2))
    p.append(part(s.box(ta0 - 0.7, ta1 + 0.7, to0 - 0.7, to1 + 0.7), 18.2, 19.0))
    p.append(part(s.box(ta0, ta1, to0, to1), 19.0, 22.8))
    p.append(part(s.box(ta0 - 0.6, ta1 + 0.6, to0 - 0.6, to1 + 0.6), 22.8, 23.5))
    for box in ((ta0, ta1, to0, to0 + t), (ta0, ta1, to1 - t, to1), (ta0, ta0 + t, to0, to1), (ta1 - t, ta1, to0, to1)):
        p.append(part(s.box(*box), 23.5, 24.5))

    # The glazed box on the roof beside the tower.
    p.append(part(s.box(-10.3, -5.8, -6.0, 0.5), 19.0, 22.0))

    # The east loggia: arched doors under a cornice, a balustraded terrace on top.
    la0, la1, lo0, lo1 = 13.3, 22.0, 0.1, 9.5
    p.append(part(s.box(la0, la1, lo0, lo1), 0, 5.8))
    p.append(part(s.box(la0, la1 + 0.5, lo0 - 0.5, lo1 + 0.5), 5.8, 6.3))
    for box in ((la0, la1, lo0, lo0 + 0.3), (la0, la1, lo1 - 0.3, lo1), (la1 - 0.3, la1, lo0, lo1)):
        p.append(part(s.box(*box), 6.3, 7.2))

    # The ground the villa covers: the mapped footprint with the garden terrace.
    o = s.ring([(ta0, to1), (ta0, to0), (a1 + 2.6, to0), (a1 + 2.6, o0), (a1, o0), (a1, lo0), (la1, lo0), (la1, lo1),
                (a1, lo1), (a1, o1), (a0, o1), (a0, to1)])
    # Its mark: the corner tower with its arched top storey and finials beside the three brick floors.
    mark = ['#.#........',
            '###........',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#####.#####']
    # From the Serrano gate, as in the photographs: the camera looks east-north-east at the Serrano front, the tower
    # on the left.
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
