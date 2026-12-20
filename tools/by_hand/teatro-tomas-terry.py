"""Teatro Tomás Terry, Avenida 56 at Calle 27, on the north side of Parque José Martí, Cienfuegos.

A neoclassical horseshoe theatre, built from December 1887 and opened on 12 February 1890, paid for by the heirs of the
sugar planter Tomás Terry. Its front faces south over the park: two storeys under one cornice, a ground floor arcade of
five round arches between two end bays with doors, five tall windows with a balcony above, and over the middle an attic
carrying three round-headed gables with mosaic panels, set between pinnacles. Behind it the auditorium and stage
stand under one long gabled metal roof, ridge running north, with lower flat-roofed wings down both sides.

Sources: five photographs on Wikimedia Commons: the front face-on from the park ("Teatro Tomás Terry Cienfuegos.jpg",
"Teatro Tomas Terry - 2008 - panoramio.jpg"), the corner of Avenida 56 and Calle 27 from the southwest ("Cienfuegos
theatre terry.JPG", the west side with the tall front block, a lower side wing and a taller block at the back), an oblique
of the front from the west ("Lateral del Teatro Tomás Terry - panoramio.jpg", showing the gables' rounded hoods) and an
early colour postcard ("Cienfuegos - Teatro Terry (2).jpg", the east side, as tall as the front for some way back). An
aerial image (Esri World Imagery) shows the red flat roof of the front block, the grey-and-white gabled roof over the hall
(about 27 m across) and the red flat roofs of the side wings, about 6 m wide on the west and 4 m on the east.

No heights or plan dimensions are published. The plan, 37 m by 46 m, is OpenStreetMap's (way 324152968), which agrees with
the aerial image; its 4 m step at the front, under the arcade, is drawn as the low platform with steps that the corner
photograph shows, as the photographs show no projecting front at either storey. All heights are estimates scaled from the
two face-on photographs, with the 37 m front as the yardstick: the balcony line about 8.5 m, the main cornice 16.5 m, the
attic 17.5 m and the tops of the gables 21 m. The hall's eaves (15.5 m) and ridge (20.5 m) are kept low enough to stay
hidden behind the attic from the park, as the photographs show. The side wings (11 m), the tall stretch of the east side
(16 m, from the postcard) and the back block on Calle 27 (15.5 m) are read from the corner photograph and the postcard.

`along` runs west along the front on Avenida 56, from the southeast corner (along 0) to the corner on Calle 27
(along 37.1); `out` runs north from the front (out 0) to the back (out 46).
"""


def draw(h):
    s = h.site(276.5, 22.1464386, -80.4525577)
    part = h.part
    # The ground the building covers, as OpenStreetMap maps it: the plan and the platform under the arcade.
    outline = s.ring([(0.0, 0.0), (6.3, 0.0), (6.3, -4.4), (32.6, -4.2), (32.5, -0.1), (37.1, 0.0), (36.8, 46.0), (-0.3, 45.8)])
    p = []
    # The platform and steps before the arcade.
    p.append(part(s.box(6.3, 32.6, -4.3, 0), 0, 0.6))
    # The front block: two storeys under one cornice, the east end bay (along 0 to 6.3), the arcade and the five windows
    # above it, the west end bay on Calle 27 (along 32.5 to 37.1).
    p.append(part(s.box(0, 37.0, 0, 12.0), 0, 16.5))
    # The balcony over the arcade, on its brackets.
    p.append(part(s.box(6.8, 32.0, -1.0, 0), 7.6, 8.6))
    # The attic over the five middle bays, carrying the gables.
    p.append(part(s.box(9.5, 29.0, 0.4, 3.5), 16.5, 17.6))
    # The three round-headed mosaic gables, each with its rounded hood running back.
    for c in (14.2, 19.3, 24.4):
        p.append(part(s.box(c - 2.0, c + 2.0, 0.4, 5.0), 17.6, 21.0, 2.0, 'round'))
    # The four pinnacles between and beside them.
    for c in (11.7, 16.75, 21.85, 26.9):
        p.append(part(s.box(c - 0.45, c + 0.45, 0.5, 1.4), 17.6, 20.0, 0.8, 'pyramidal'))
    # Balustrades over the end bays.
    p.append(part(s.box(0, 6.3, 0, 2.0), 16.5, 17.3))
    p.append(part(s.box(32.5, 37.0, 0, 2.0), 16.5, 17.3))
    # The hall: auditorium and stage under one gabled roof, ridge running north.
    p.append(part(s.box(4.0, 31.0, 12.0, 46.0), 0, 20.5, 5.0, 'gabled'))
    # The east side wing: as tall as the front for two bays (the postcard), then lower.
    p.append(part(s.box(0, 4.0, 12.0, 22.0), 0, 16.0))
    p.append(part(s.box(-0.2, 4.0, 22.0, 45.9), 0, 11.0))
    # The west side wing on Calle 27, lower, and the taller block at its back.
    p.append(part(s.box(31.0, 37.0, 12.0, 37.0), 0, 11.0))
    p.append(part(s.box(31.0, 36.8, 37.0, 46.0), 0, 15.5))
    # Its mark: the three round gables over the cornice, the five windows and the arcade.
    mark = ['..#..#..#..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the park, as in the photographs: the camera looks north at the front.
    return {'o': [outline], 'p': p, 'v': 6, 'g': mark}
