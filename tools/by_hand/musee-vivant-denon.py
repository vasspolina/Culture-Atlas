"""Musée Vivant Denon, 3 rue Boichot and place de l'Hôtel de Ville, Chalon-sur-Saône.

The building of the free drawing school of 1821, set in part of the Ursuline convent of 1627 and a museum since 1866
(museedenon.com), with the former girls' school along rue Boichot behind it, added in 1957. The front on the square
is a tall storey on a stone base: seven arched bays, the middle three behind four Ionic columns under a raised entablature.

Sources: IGN LiDAR HD (surface less terrain) for heights; OpenStreetMap way 121570791, named for the museum, for the walls (the scan
agrees); the IGN aerial; photographs of the front and both corners (monumentum.fr, museedenon.com) with the name in gilt letters.
Measured above the square: base 3.0, side parts of the front 11.2, its middle 11.5, main roof 9.8 to 13.9, link behind 9.5, rear
pavilions 13.3 to 14.6 and 13.2 to 14.4, long gallery 10.7 to 12.1. Read from a photograph against those: the columns' head 8.8.
Left out: reliefs, chimneys, the gallery's roof light, the sheds in the court.

`along` runs east along the square, `out` south towards it, from the pin, which is on the building.
"""


def draw(h):
    s = h.site(78.4, 46.780947, 4.852293)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def roof(a0, a1, o0, o1, eave, top, shape):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top, round(top - eave, 2), shape))

    # the front: base, wall, columns and entablature
    box(-11.5, 12.7, 1.6, 4.5, 3.0)
    box(-11.7, 11.9, -1, 1.6, 11.2)
    for a in (-3.9, -1, 1.9, 4.8):
        p.append(h.part(s.circle(a, 2.6, 0.45, 16), 3.0, 8.8))
    box(-4.9, 5.8, 1.6, 3.2, 11.5, 8.8)
    # main block under its hipped roof, the low link behind
    roof(-11.9, 11.7, -21.5, -1, 9.8, 13.9, 'hipped')
    box(-12.5, 11.2, -24.5, -21.5, 9.5)
    # the wing along the side street: pavilion, gallery, pavilion
    roof(0.9, 11, -32, -24.5, 13.3, 14.6, 'hipped')
    p.append(h.part(s.ring([(0.7, -32), (10.5, -32), (9.7, -50), (0.1, -50)]), 0, 12.1, 1.4, 'gabled'))
    p.append(h.part(s.ring([(0.1, -50), (9.7, -50), (9.3, -59.6), (-0.3, -58.7)]), 0, 14.4, 1.2, 'hipped'))
    o = [(-11.5, 4.5), (12.7, 4.5), (11.4, -8.6), (9.3, -59.6), (-0.3, -58.7), (0.8, -32), (0.9, -24.5), (-12.5, -24.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 335, 'g': [
        '...#####...',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '###########',
    ]}
