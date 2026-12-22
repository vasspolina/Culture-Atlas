"""Kunsthalle Praha, Klárov 5, Prague: the former Zenger transformer station (Vilém Kvasnička, built 1930 to 1932 for
the Prague electricity works), converted to an art museum by Schindler Seko Architekti and opened in February 2022.

A neoclassical industrial building on an almost triangular plot. Its known side is the west facade on the street at
Klárov: two hipped pavilions of plinth and three storeys, the narrow north one with its tower behind, the wider south
one the end of the long south wing, and between them a lower block of a double-height hall with tall windows and a set-
back gallery storey under a hipped roof. Behind that the middle of the block has flat roofs, where the conversion put a
one-storey terrazzo superstructure in place of the old technical terrace, with a taller box at its west end.

Sources: OpenStreetMap way 30875119 "Kunsthalle Praha" (old_name Zengerova transformační stanice) and its parts
480200021 (south wing), 480200022 (north pavilion), 480200019 (tower) and the low north-east annex. Those outlines
match the Esri World Imagery aerial to about a metre and are kept. Photographs seen: archiweb.cz gallery (Petr Šmídek,
2022: west facade, north pavilion, the north side with the white superstructure), Wikimedia Commons "Praha Mala Strana
Klarov 5 Kunsthalle", "Kunsthalle Praha, March 2026", "Chotkova (dolní část) a Klárov". Published: architects, dates,
5,700 m2 floor area, the tower as the highest point (Wikipedia), the one-storey superstructure with a flat roof
(archiweb). Estimated from storey counts in the photographs: every height (pavilion eaves 13.5 m, ridges 19 m, the
central block's eave 12 m, flat middle 10 m, superstructure 13.5 m and 16.5 m, tower 21 m). The street photographs
show nothing of the superstructure over the street block's roof, so it is kept low. Its plan is read from the aerial.

Frame: h.site(343) at the building's south-west corner: `along` runs north-north-west along the street facade (0 at
the south wing, 43 at the north pavilion), `out` runs east-north-east into the block, in metres.
"""

LAT, LON = 50.09209, 14.409619


def draw(h):
    s = h.site(343, LAT, LON)
    part = h.part
    m = h.mapped or {}
    p = []
    # South wing, its west end the right-hand pavilion of the facade (way 480200021).
    p.append(part(s.ring([(0.0, 0.0), (12.9, -0.1), (13.1, 52.4), (0.2, 52.4)]), 0, 19, 5.5, 'hipped'))
    # North pavilion (480200022): narrow, steep hipped roof.
    p.append(part(s.ring([(35.0, -0.3), (43.1, 0.0), (43.3, 13.0), (35.4, 13.0)]), 0, 19.5, 6, 'hipped'))
    # The tower behind it (480200019), the highest point.
    p.append(part(s.ring([(35.4, 13.0), (39.5, 13.0), (39.5, 16.2), (38.9, 17.0), (35.5, 16.9)]), 0, 21))
    # The street block between the pavilions: hall and gallery storey under a lower hipped roof.
    p.append(part(s.box(12.9, 35.2, 1.9, 8.6), 0, 15.5, 3.5, 'hipped'))
    # The flat-roofed middle of the block, its north side stepping back along the plot.
    mid = s.ring([(12.9, 8.5), (35.4, 8.5), (35.4, 13.0), (35.5, 16.9), (35.8, 24.3), (31.0, 31.0), (26.9, 31.2),
                  (27.0, 37.1), (22.0, 44.4), (17.3, 44.2), (16.5, 45.3), (13.1, 45.2)])
    p.append(part(mid, 0, 10))
    # The 2022 superstructure: a long one-storey box, and a taller box at its west end.
    p.append(part(s.ring([(13.6, 9.2), (26.0, 9.2), (26.5, 36.5), (22.0, 43.2), (13.6, 43.2)]), 10, 13.5))
    p.append(part(s.ring([(25.0, 10.5), (34.8, 10.5), (35.0, 24.3), (31.0, 30.0), (25.0, 30.0)]), 10, 16.5))
    # Low annex at the north-east corner.
    p.append(part(s.ring([(11.2, 56.3), (11.0, 52.4), (2.0, 52.4), (2.1, 56.7), (2.8, 57.8), (9.5, 57.8), (10.5, 57.4)]),
                  0, 6.4))
    o = m.get('o') or [s.ring([(0.0, 0.0), (43.1, 0.0), (43.3, 13.0), (35.5, 16.9), (35.8, 24.3), (31.0, 31.0),
                               (22.0, 44.4), (13.1, 45.2), (13.1, 52.4), (11.2, 56.3), (9.5, 57.8), (2.8, 57.8),
                               (2.0, 52.4), (0.2, 52.4)])]
    # The west facade: two hipped pavilions, the lower hall between them with its tall windows.
    mark = ['.#.......#.',
            '###.....###',
            '###.....###',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # The west facade faces west-south-west onto the street, so the camera looks east-north-east.
    return {'o': o, 'p': p, 'v': 73, 'g': mark}
