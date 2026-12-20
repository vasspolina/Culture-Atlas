"""Museo Romantico de Trinidad: the Palacio Brunet, Calle Fernando Hernandez Echerri (Cristo) 52 at the corner of Simon
Bolivar (Desengano), on the north-east corner of the Plaza Mayor of Trinidad, next to the parish church across Bolivar.
A courtyard house whose ground floor dates from 1740; Jose Mariano Borrell y Padron added the upper floor in 1808.
Restored from 1964, museum since 1974. Architect not recorded.

Sources: the record (EcuRed, Spanish Wikipedia, Escambray); eight Wikimedia Commons photographs (Category:Palacio Brunet
(Trinidad, Cuba): the plaza front straight on, the corner from the plaza with the long Bolivar side, a 1950s print,
an interior), which show a two-storey front of five round arches below, four windows and a balcony running the full
width above, a parapet with urns on the piers, and a long Bolivar side of seven upper bays with tiled roofs rising
behind the parapet; OpenStreetMap, which maps a node "Museo Romantico" at the pin but no outline (the neighbours, No.
54 to the north-west and the Cochera de Brunet behind on Bolivar, are mapped and bound it); and Google aerial imagery
lined up with those neighbours, which shows the roofs: a flat strip behind the front parapet, a tiled range across
the front, a flat gallery on its patio side, a tiled range down Bolivar, a smaller tiled range on the north-west side,
a flat range across the back, and a patio of about 7 by 9 m. The imagery is slightly oblique (roofs lean about 2.5 m
north-west), so the frame is set on the ground line, which then agrees with the mapped neighbours.
Published: the address, the dates, two storeys, the five arches. Measured from imagery: the 24 m front, the 32 m
Bolivar side (the two meet at about 78 degrees, not square), the 21 m back, the ranges and the patio. Estimated from
the photographs against the 24 m front: walls 10.8 m, parapet 11.8 m, urns 1.1 m, tiled roofs 2 m, balcony at 6 m.
`along` runs north-north-west along the plaza front (bearing 327) from its south corner at Bolivar, `out` runs
north-east into the house. The pin (along 10, out 4.3) is on the front range.
"""


def draw(h):
    s = h.site(327, 21.805435, -79.984312)
    part = h.part

    def bol(o):          # the Bolivar facade, leaning back from the corner
        return 0.193 * o

    def nw(o):           # the north-west party wall
        return 24.1 + 0.12 * o

    def back(a):         # the back wall
        return 32.4 - (a - 6.3) * 0.123

    def band(a0, a1, o0, o1):
        """A quadrilateral from out o0 to o1, between along a0 and a1 (numbers or functions of out)."""
        f = lambda a, o: a(o) if callable(a) else a
        return s.ring([(f(a0, o0), o0), (f(a1, o0), o0), (f(a1, o1), o1), (f(a0, o1), o1)])

    in_bol = lambda o: bol(o) + 0.6
    p = []
    # Front range: flat strip behind the plaza parapet, the tiled range behind it, the flat gallery to the patio.
    p.append(part(band(bol, nw, 0, 3.4), 0, 11.8))
    p.append(part(band(in_bol, nw, 3.4, 15.0), 0, 12.9, 2.1, 'hipped'))
    p.append(part(band(in_bol, nw, 15.0, 18.5), 0, 10.4))
    # The parapet down the Bolivar side, the full length of the house.
    p.append(part(band(bol, in_bol, 3.4, back(6.3)), 0, 11.8))
    # Round the patio (along 12 to 19, out 18.5 to 28.5): the Bolivar range, the north-west range, the back range.
    p.append(part(band(in_bol, 12.0, 18.5, 28.5), 0, 12.8, 2.0, 'hipped'))
    p.append(part(band(19.0, nw, 18.5, 28.5), 0, 12.4, 1.8, 'hipped'))
    p.append(part(s.ring([(in_bol(28.5), 28.5), (nw(28.5), 28.5), (nw(29.6), back(nw(29.6))), (in_bol(32.4), back(in_bol(32.4)))]),
                  0, 10.8))
    # The patio galleries (low flat roofs on its four sides).
    p.append(part(band(12.0, 19.0, 18.5, 20.0), 0, 7.5))
    p.append(part(band(12.0, 19.0, 27.0, 28.5), 0, 7.5))
    # The balcony along the whole front, and round the corner for two bays down Bolivar.
    p.append(part(s.box(0.2, 24.0, -1.0, 0), 5.9, 6.3))
    p.append(part(s.ring([(-0.98, 0.2), (0, 0), (bol(8.5), 8.5), (bol(8.5) - 0.98, 8.5 + 0.19)]), 5.9, 6.3))
    # Urns on the parapet piers: six across the front, three on the Bolivar side.
    for a in (0.5, 5.1, 9.7, 14.3, 18.9, 23.5):
        p.append(part(s.box(a - 0.3, a + 0.3, 0.1, 0.7), 11.8, 12.9, 0.8, 'onion'))
    for o in (4.5, 8.5, 12.5):
        a = bol(o) + 0.3
        p.append(part(s.box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 11.8, 12.9, 0.8, 'onion'))
    o = s.ring([(0, 0), (nw(0), 0), (nw(29.6), back(nw(29.6))), (bol(32.4), back(bol(32.4)))])
    # Its mark: the plaza front, urns on the parapet, four windows and the balcony, five arches below.
    mark = ['#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the plaza, looking north-north-east at the corner: the arched front and the long Bolivar side.
    return {'o': [o], 'p': p, 'v': 20, 'g': mark}
