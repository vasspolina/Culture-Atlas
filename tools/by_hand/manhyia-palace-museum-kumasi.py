"""Manhyia Palace Museum, Manhyia, Kumasi: the old Manhyia Palace (built 1925 as the residence of the Asantehene
Prempeh I on his return from exile; used as the palace until 1995, when it was remodelled and opened as a museum in
August 1995; renovated and extended 2021). No architect is named in the sources.

Sources: the Manhyia Palace and Manhyia Palace Museum Wikipedia articles (two storeys, open verandas on both floors);
photographs of the front on Wikimedia Commons ("Manhyia Palace Museum (Kumasi, Ghana 2017).jpg", close and square on;
"Manhyia Palace Museum.jpg", from the front left, before the building was repainted; "Manhyia Palace – Panorama.jpg"
and "The Historic Heart of Asanteman.jpg", the whole front from the car park). They show a two-storey block under a
red corrugated half-hipped roof (a small gable at the top of each hip), a two-storey porch in the middle of the front
on four columns, with an arcaded balustrade at first-floor level and an arched loggia recessed into the upper storey
behind it, and single-storey end bays (an open veranda at the northwest end, a glazed room at the southeast end)
whose roofs are terraces behind arcaded parapets. The ground floor stands on a low plinth with steps up to the porch.
OpenStreetMap maps the building as way 678379052 (unnamed; the museum's node 3577283361 lies inside it): about
17.5 by 13 m with the porch on the southwest side. Esri World Imagery shows the red roof about 21 m long on the
southwest front, ending about 3.5 m further southeast than that outline, and the same 13 m depth; the outline's west
corner and northwest side are kept, the front is lengthened to 21 m. A long roof of many small parallel ridges stands
against the back (northeast), probably the 2021 extension; no photograph of it was found and it is not drawn.
No dimensions are published. Estimated from the photographs, scaled to the 21 m front: the ground storey to its
cornice and the terraces 4.0 m, the parapets to 4.9 m, the upper storey to its eave 7.1 m, the ridge 10.0 m; the
upper storey 16.8 m long, leaving end bays of 2.1 m; the porch 7.2 m wide and 2.4 m deep, its columns 3.6 m.
`along` runs southeast along the front from the west corner; `out` runs southwest, out of the front towards the car
park; the origin is the west corner of the mapped outline.
"""

L, D = 21.0, 13.5          # the ground storey: length of the front, depth
E = 2.1                    # the single-storey end bays
P0, P1, PD = 6.9, 14.1, 2.4  # the porch: from, to, depth


def draw(h):
    s = h.site(138.2, 6.704189, -1.616025)
    part = h.part
    box = s.box
    p = []
    # The ground storey on its plinth, to the cornice; the end bays' roofs are terraces at this level.
    p.append(part(box(0, L, -D, 0), 0, 4.0))
    # Arcaded parapets round the two terraces, front and ends.
    for a0, a1 in ((0, E), (L - E, L)):
        p.append(part(box(a0, a1, -0.25, 0), 4.0, 4.9))
    p.append(part(box(0, 0.25, -D, 0), 4.0, 4.9))
    p.append(part(box(L - 0.25, L, -D, 0), 4.0, 4.9))
    # The upper storey: the back of it full width; at the front the walls either side of the loggia, and the lintel
    # over the loggia's arch.
    p.append(part(box(E, L - E, -D, -1.5), 4.0, 7.1))
    p.append(part(box(E, P0 + 0.6, -1.5, 0), 4.0, 7.1))
    p.append(part(box(P1 - 0.6, L - E, -1.5, 0), 4.0, 7.1))
    p.append(part(box(P0 + 0.6, P1 - 0.6, -1.5, 0), 6.3, 7.1))
    # The red half-hipped roof, overhanging the upper walls by 0.6 m, a small gable at the top of each hip.
    p.append(part(box(E - 0.6, L - E + 0.6, -D - 0.6, 0.6), 7.0, 10.0, 3.0, 'half-hipped'))
    # The porch: steps, four columns, the first-floor deck and its arcaded balustrade.
    p.append(part(box(P0 - 0.5, P1 + 0.5, 0, PD + 1.0), 0, 0.5))
    w = P1 - P0
    for f in (0.04, 0.27, 0.73, 0.96):
        a = P0 + f * w
        p.append(part(box(a - 0.28, a + 0.28, PD - 0.6, PD - 0.04), 0.5, 3.6))
    p.append(part(box(P0, P1, 0, PD), 3.6, 4.1))
    p.append(part(box(P0, P1, PD - 0.25, PD), 4.1, 5.0))
    p.append(part(box(P0, P0 + 0.25, 0, PD), 4.1, 5.0))
    p.append(part(box(P1 - 0.25, P1, 0, PD), 4.1, 5.0))
    # The ground covered: the ground storey and the porch.
    o = s.ring([(0, -D), (L, -D), (L, 0), (P1 + 0.5, 0), (P1 + 0.5, PD + 1.0), (P0 - 0.5, PD + 1.0), (P0 - 0.5, 0),
                (0, 0)])
    # Its mark: the half-hipped roof with its gablet, the upper storey with the loggia, the terraces, the porch columns.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#.##.##.#.',
            '.###...###.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The front faces southwest over the car park: the camera looks northeast.
    return {'o': [o], 'p': p, 'v': 48, 'g': mark}
