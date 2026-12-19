"""IMS Paulista, Instituto Moreira Salles, Avenida Paulista 2424 (Andrade Morettin Arquitetos, competition 2011, opened 2017).

A narrow, deep glass block on a mid-block lot, its short end to the avenue: a steel frame wrapped in a second skin of
translucent white glass, lifted off the street on an open ground floor, and cut across at about 17 m by the elevated
plaza (the museum's "ground floor" moved up, reached by escalator), with a set-back attic and a technical platform on
the roof. Sources: the architects' long section published on ArchDaily (884453), which gives the levels (street
+816.90, plaza +833.90, top floor +854.95, attic +861.42, roof platform +864.25) and the structural bays (41.3 m in
all); the ArchDaily photographs from across the avenue and from the Consolação overpass; OpenStreetMap way 315938639
(named IMS Paulista, height 45), a clean 13.7 by 40.1 m rectangle that agrees with the section's length and with the
photographs' width-to-height ratio, kept as the outline. Heights above street level from the section: plaza floor
17.0 m, attic roof 44.5 m, platform 47.35 m (published levels); the box's underside (3.9 m), the top of the glass skin
(40.6 m), the plaza band's limits and the setbacks of attic and platform are read off the drawing (estimates within
about half a metre). The ground floor's enclosed café and shop at the back are read off the section; the columns are
placed by eye. `along` runs north-west along the avenue frontage, centred on it; `out` runs from the avenue (out = 0)
back into the lot (the rear wall at out = 40.1).
"""


def draw(h):
    s = h.site(316.5, -23.55619635, -46.662077)
    part = h.part
    w, d = 6.83, 40.1            # half the width, the depth
    p = []
    # The open ground floor: the café and shop enclosed at the back, the rest a covered plaza under the box, and the
    # steel columns that carry the box down to the street.
    p.append(part(s.box(-w + 0.3, w - 0.3, 29.2, d - 0.2), 0, 3.9))
    for a, o in ((-w + 0.4, 0.6), (w - 0.4, 0.6), (-w + 0.4, 15.0), (w - 0.4, 15.0), (-w + 0.4, 25.5), (w - 0.4, 25.5)):
        p.append(part(s.box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 0, 3.9))
    # The lower box: the media library, cinema and foyer floors in their glass skin.
    p.append(part(s.box(-w, w, 0, d), 3.9, 17.5))
    # The elevated plaza: open at both ends behind its railings, the floor plate set in under the upper box.
    p.append(part(s.box(-w + 0.3, w - 0.3, 1.6, d - 1.6), 17.5, 20.2))
    # The upper box: the exhibition floors, the glass skin up to its parapet.
    p.append(part(s.box(-w, w, 0, d), 20.2, 40.6))
    # The attic, set back from both ends, its roof slab overhanging it, and the technical platform on top.
    p.append(part(s.box(-w + 0.8, w - 0.8, 5.5, d - 3.0), 40.6, 44.5))
    p.append(part(s.box(-w + 0.5, w - 0.5, 2.0, d - 1.4), 44.5, 45.0))
    p.append(part(s.box(-w + 1.5, w - 1.5, 8.0, d - 3.4), 45.0, 47.35))
    o = s.box(-w, w, 0, d)
    # Its mark: the avenue front, the attic on the glass box, the open plaza band across it and the open ground below.
    mark = ['..#####..',
            '.#######.',
            '.#.#.#.#.',
            '.#.#.#.#.',
            '.#######.',
            '.#.....#.',
            '.#######.',
            '.#.#.#.#.',
            '.#######.',
            '.#.....#.',
            '.#.....#.']
    # Seen from Avenida Paulista, as in the photographs: the camera looks north-east at the short front.
    return {'o': [o], 'p': p, 'v': 46, 'g': mark}
