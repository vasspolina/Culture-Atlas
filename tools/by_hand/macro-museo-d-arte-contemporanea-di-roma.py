"""MACRO, Museo d'Arte Contemporanea di Roma, Via Nizza 138 (the former Peroni brewery, Gustavo Giovannoni, 1912 to
1932; new wing, foyer and roof terrace by Odile Decq, competition 2001, opened 2010).

The museum fills the north end of the block between Via Nizza (north-west), Via Cagliari (north-east) and Via Reggio
Emilia (south-west). Decq's wing takes the corner of Via Nizza and Via Cagliari: behind the old brewery wall on Via
Cagliari, topped by a band of glass, and at the corner a box of mirror glass cantilevered over a recessed, dark ground
storey and the entrance garden. On Via Nizza it meets a brewery hall with a hipped roof. Inside the wing is the foyer,
lit by a large glass roof, with the red auditorium hanging in it; above it all is a public roof terrace with planted
beds. From the foyer a glazed passage leads south-west to the two brewery wings on Via Reggio Emilia, which face each
other across a covered street under a gabled glass roof, with the old "Scuderie" gate on Via Reggio Emilia.

Sources: Decq's roof plan and ground-floor plan (ArchDaily, 2014), which set out the corner box, the garden, the glass
roof and the two Reggio Emilia wings with their covered street; the corner photograph by L. Filetici (ArchDaily); the
Wikimedia Commons views "Roma - Museo di arte contemporanea - Ingresso in via Nizza - 2024-09-06" and "... MACRO -
2024-09-09" (the glass box from Via Nizza), "Le MACRO musee d'art contemporain de Rome (34233071971).jpg" (the covered
street), "Museu-macro-via-reggio-emilia-2024.jpg" and "Macro Rome2.jpg" (the Scuderie front); Esri World Imagery of
the block (the hipped roof, the planted terrace, the dark glass roof, the garden). Plan positions are OpenStreetMap's
outline and building parts (the relation "MACRO - Museo d'Arte Contemporanea di Roma"), which fit the plans and the
aerial view; the Reggio Emilia wings are split into the two wings and the street from the plan. No heights are
published: all are estimated from the photographs, against the six-storey houses around: the Via Cagliari wall and
the roof terrace at 12.5 m, the glass band and the corner box to 16.5 m, the box lifted 4.5 m above the pavement, the
glass roof over the foyer 1.5 m above the terrace, the hall on Via Nizza 13 m to the eaves and 17.5 m to the ridge, the
Reggio Emilia wings 12 m to the eaves, the glass roof between them to 15.5 m. The ramp across the terrace is left out.

`along` runs south-west (bearing 227.3), square to Via Cagliari, from the Via Cagliari front (along = 0) towards Via
Reggio Emilia (along = 110.8); `out` runs north-west along Via Cagliari, so the corner of Via Nizza and Via Cagliari
is the origin, the Via Nizza front slants from out = 0 at the corner to out = 11 at along = 51, and the south-east end
of the wing is at out = -68.7. The pin stands on the foyer's glass roof.
"""

# OpenStreetMap's outline of the museum and of its entrance garden, in the frame below.
OUTER = [(50.1, -68.7), (31.9, -68.8), (31.7, -62.4), (0.1, -63.3), (0.0, 0.0), (4.1, 1.0), (7.5, 1.7), (14.8, 3.4),
         (21.5, 4.8), (51.4, 11.0), (51.9, 0.9), (52.0, -1.2), (52.4, -8.2), (54.2, -7.9), (60.7, -7.6), (60.8, -21.5),
         (72.8, -21.2), (72.8, -23.5), (83.5, -23.3), (84.2, -23.2), (95.8, -23.0), (110.1, -22.5), (110.5, -35.1),
         (110.8, -46.4), (67.4, -47.7), (67.8, -61.8), (67.9, -62.8), (68.0, -68.2)]
GARDEN = [(7.3, -7.8), (11.5, -24.9), (15.3, -23.1), (15.5, -9.2), (15.1, -3.6)]


def draw(h):
    s = h.site(227.3, 41.9136297, 12.5030472)
    part = h.part
    p = []
    # Decq's wing behind the brewery walls: everything up to the roof terrace, round the garden, short of the corner box.
    wing = [(0.0, -10.0), (7.84, -10.0), (11.5, -24.9), (15.3, -23.1), (15.5, -9.2), (19.8, -9.5), (49.1, -9.5),
            (49.0, -23.5), (49.2, -33.1), (49.3, -38.4), (50.1, -68.7), (31.9, -68.8), (31.7, -62.4), (0.1, -63.3)]
    p.append(part(s.ring(wing), 0, 12.5))
    # The band of glass along the top of the Via Cagliari wall.
    p.append(part(s.ring([(0.0, -63.3), (3.0, -63.2), (3.0, -10.0), (0.0, -10.0)]), 12.5, 16.5))
    # The corner box of mirror glass, lifted over the dark ground storey and the tip of the garden.
    p.append(part(s.ring([(0.0, 0.0), (14.8, 3.4), (15.3, -10.0), (0.0, -10.0)]), 4.5, 16.5))
    # Under it, the glazed café on the corner; the rest is the garden behind a glass screen.
    p.append(part(s.ring([(1.0, -9.0), (6.5, -9.0), (6.5, 0.3), (1.0, -0.6)]), 0, 4.5))
    # The glass roof over the foyer, on the terrace (OpenStreetMap's roof part).
    p.append(part(s.ring([(38.2, -25.2), (21.5, -20.9), (19.0, -37.1), (38.7, -38.8)]), 12.5, 14.0))
    # The folded raised deck at the south-east end of the terrace, over the exhibition hall.
    p.append(part(s.box(17, 37, -56, -44), 12.5, 15.0, 2.5, 'hipped'))
    # The brewery hall on Via Nizza, with its hipped roof.
    hall = [(15.1, -3.6), (15.5, -9.2), (19.8, -9.5), (49.1, -9.5), (52.3, -9.7), (52.4, -8.2), (52.0, -1.2), (51.9, 0.9),
            (51.4, 11.0), (21.5, 4.8), (14.8, 3.4)]
    p.append(part(s.ring(hall), 0, 17.5, 4.5, 'hipped'))
    # The link behind it towards the Reggio Emilia wings, and the block along the south-west side of the wing.
    p.append(part(s.ring([(49.0, -23.5), (49.1, -9.5), (52.3, -9.7), (52.4, -8.2), (60.7, -7.6), (60.8, -21.5),
                          (60.9, -23.2)]), 0, 12.0))
    p.append(part(s.box(49.2, 67.2, -47.5, -23.4), 0, 12.0))
    p.append(part(s.ring([(49.3, -47.5), (67.4, -47.7), (67.8, -61.8), (68.0, -68.2), (50.1, -68.7)]), 0, 12.0))
    # The two brewery wings on Via Reggio Emilia, and the gabled glass roof over the street between them.
    p.append(part(s.box(67.2, 110.8, -46.4, -38.4), 0, 14.0, 2.0, 'gabled'))
    p.append(part(s.box(67.2, 110.3, -30.5, -22.6), 0, 14.0, 2.0, 'gabled'))
    p.append(part(s.box(67.2, 110.5, -38.4, -30.5), 12.0, 15.5, 3.5, 'gabled'))
    o = [s.ring(OUTER), s.ring(GARDEN)]
    # Its mark: the hipped hall on Via Nizza and the glass box floating over the dark corner.
    mark = ['.....######',
            '.###.######',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#####',
            '#####......',
            '##.##.....#',
            '###########']
    # Seen from the corner of Via Nizza and Via Cagliari, the camera looking south at the glass box.
    return {'o': o, 'p': p, 'v': 185, 'g': mark}
