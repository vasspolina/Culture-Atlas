"""Musee de l'Homme, Paris: the Passy wing of the Palais de Chaillot (Jacques Carlu, Louis-Hippolyte Boileau and Leon
Azema, 1935 to 1937, on the curved wings of Davioud's Trocadero of 1878; the museum reopened in 2015).

The wing is shared with the Musee national de la Marine, which holds its southern half; the record's pin stands on the
head pavilion on the Place du Trocadero, where the Musee de l'Homme has its entrance. OpenStreetMap outlines the wing
well (the head pavilion with the columns of its parvis front, the curved gallery and the end pavilion near the Seine)
but stands all of it at one height of 30 m. Here the outline is kept and the volumes are set from the view from the
Eiffel Tower ("Palais de Chaillot du Eiffel.jpg", Wikimedia Commons) and two views along the parvis colonnade, scaled
by the parvis between the two pavilions (52 m in the mapped outlines). Published: the curved wings, kept from the old
Trocadero, are 195 m long; the palace is given as about 30 m high. Estimated from the photograph: the head pavilion's
main block to its cornice 27 m, its attic 34 m, the parvis portico 20 m, the curved gallery 21 m at the colonnade
and 22.5 m behind it, the end pavilion 24 m with an attic to 31 m. The ground falls from the Place du Trocadero to the Seine; heights are taken from the
foot of each part on the garden side. `along` runs down the palace's axis from the Place du Trocadero towards the
Eiffel Tower (south-east); `out` runs south-west, away from the parvis: the parvis front is at out = -22, the curved
gallery swings out to the end pavilion at along 64 to 99, out 131 to 167.
"""


def draw(h):
    s = h.site(133.5, 48.86205, 2.28765)
    part = h.part
    # The ground the wing covers, as OpenStreetMap outlines it.
    ring = [
        (2.287292, 48.861998), (2.287356, 48.861958), (2.287243, 48.861871), (2.287036, 48.861693),
        (2.286847, 48.861494), (2.286753, 48.86135), (2.286715, 48.86128), (2.286672, 48.861185),
        (2.286641, 48.861092), (2.286633, 48.86105), (2.286628, 48.860976), (2.286631, 48.860928),
        (2.286645, 48.860858), (2.286671, 48.860791), (2.286701, 48.860736), (2.286745, 48.860675),
        (2.286797, 48.86062), (2.286748, 48.860586), (2.286825, 48.860538), (2.286805, 48.860525),
        (2.28685, 48.860495), (2.286843, 48.860489), (2.287005, 48.860383), (2.287014, 48.86039),
        (2.28706, 48.86036), (2.287104, 48.86039), (2.287114, 48.860385), (2.287273, 48.860495),
        (2.287266, 48.860501), (2.287308, 48.86053), (2.287263, 48.86056), (2.287333, 48.860608),
        (2.287313, 48.86062), (2.28732, 48.860625), (2.287246, 48.86067), (2.287158, 48.860732),
        (2.287112, 48.860773), (2.287059, 48.860838), (2.287031, 48.860889), (2.287018, 48.860945),
        (2.287018, 48.861018), (2.287048, 48.861125), (2.287104, 48.861241), (2.287158, 48.861331),
        (2.287195, 48.861383), (2.28731, 48.861512), (2.287536, 48.861705), (2.287634, 48.86178),
        (2.287644, 48.861775), (2.287713, 48.861821), (2.28777, 48.861785), (2.287805, 48.861809),
        (2.287827, 48.861795), (2.287848, 48.86181), (2.28785, 48.861849), (2.287878, 48.861883),
        (2.287926, 48.861906), (2.287969, 48.861913), (2.287999, 48.861913), (2.288021, 48.861927),
        (2.288, 48.861941), (2.288035, 48.861964), (2.287979, 48.862001), (2.288048, 48.862047),
        (2.28802, 48.862066), (2.288035, 48.862076), (2.288024, 48.862083), (2.288008, 48.862074),
        (2.287968, 48.862099), (2.287983, 48.862109), (2.287971, 48.862116), (2.287956, 48.862107),
        (2.287916, 48.862133), (2.287931, 48.862143), (2.287918, 48.862151), (2.287903, 48.862141),
        (2.287863, 48.862166), (2.287878, 48.862176), (2.287865, 48.862185), (2.28785, 48.862175),
        (2.287811, 48.8622), (2.287825, 48.86221), (2.287813, 48.862218), (2.287798, 48.862208),
        (2.287759, 48.862233), (2.287774, 48.862243), (2.287761, 48.862251), (2.287746, 48.862241),
        (2.287707, 48.862266), (2.287722, 48.862277), (2.28771, 48.862284), (2.287695, 48.862274),
        (2.287654, 48.8623), (2.28767, 48.86231), (2.287659, 48.862317), (2.287644, 48.862307),
        (2.287609, 48.862328), (2.287542, 48.86228), (2.287484, 48.862316), (2.287447, 48.862291),
        (2.287433, 48.8623), (2.287241, 48.862169), (2.287255, 48.86216), (2.287218, 48.862135),
        (2.287276, 48.862098), (2.287207, 48.862052), (2.287214, 48.862048), (2.287212, 48.862029),
        (2.28722, 48.862014), (2.287237, 48.862003), (2.287267, 48.861996), (2.287292, 48.861998)
    ]
    o = [[list(p) for p in ring]]
    p = []
    # The head pavilion: the main block with its attic, the portico on the parvis, the bay where the gallery joins,
    # and the steps of its front on the Place du Trocadero.
    p.append(part(s.box(-29.3, 27.0, -9.0, 15.0), 0, 27.0))
    p.append(part(s.box(-20.0, 17.0, -9.0, 13.5), 27.0, 34.0))
    p.append(part(s.box(-23.5, 21.0, -22.0, -9.0), 0, 20.0))
    p.append(part(s.box(-23.7, 21.0, 15.0, 24.6), 0, 22.0))
    p.append(part(s.box(-30.7, -29.3, -9.2, 11.0), 0, 24.0))
    p.append(part(s.box(-29.3, -23.5, -13.1, -9.0), 0, 20.0))
    # The curved gallery, from the head pavilion to the end pavilion, its outer and inner edges as mapped: the
    # colonnade along the garden side, 5 m deep, under the cornice; behind it the gallery, its parapet a little higher.
    outer = [s.of(q) for q in ring[1:17]]
    inner = [s.of(q) for q in ring[35:48]]          # from the end pavilion back to the head pavilion
    ca, co = 120.4, 47.9                            # the middle of the inner edge's arc

    def back(a, o, d=5.0):
        r = ((a - ca) ** 2 + (o - co) ** 2) ** 0.5
        return (a + (a - ca) / r * d, o + (o - co) / r * d)
    mid = [back(a, o) for a, o in inner]
    p.append(part(s.ring(outer + mid), 0, 22.5))
    p.append(part(s.ring(mid + list(reversed(inner))), 0, 21.0))
    # The end bay of the gallery, as high as the end pavilion's cornice, and the end pavilion with its attic.
    p.append(part(s.ring([(55.0, 156.0), (64.3, 158.5), (64.3, 130.5), (58.0, 126.5)]), 0, 24.0))
    p.append(part(s.box(64.3, 99.1, 131.5, 166.5), 0, 24.0))
    p.append(part(s.box(70.0, 95.0, 138.0, 160.0), 24.0, 31.0))
    # Its mark: the curved colonnade running into the head pavilion and its attic.
    mark = ['.......###.',
            '......#####',
            '###########',
            '#.#.#.##.##',
            '#.#.#.##.##',
            '#.#.#.##.##',
            '###########']
    # Seen from the Trocadero gardens: the camera looks west across them at the colonnade, the head pavilion at right.
    return {'o': o, 'p': p, 'v': 285, 'g': mark}
