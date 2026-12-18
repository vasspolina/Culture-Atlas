"""Statens Museum for Kunst (SMK), Solvgade 48, Copenhagen (Vilhelm Dahlerup and G. E. W. Moller, 1889 to 1896;
extension Anna Maria Indrio and Mads Moller, C. F. Moller, 1992 to 1998).

OpenStreetMap outlines the whole museum well (way 25451395, its outline kept here) but stands it as one flat block at
35 m. Sources: the entrance seen from the museum garden (Wikimedia Commons, "SMK Entrance.jpg", 2014), the extension
seen across the lake in Ostre Anlaeg ("Ostre Anlaeg og Statens Museum for Kunst.JPG"), Esri satellite imagery, and the
Danish Wikipedia and C. F. Moller project page. The old building is a long brick and limestone range facing the
garden and Solvgade to the south: a central block like a triumphal arch with an attic and a copper hipped roof, two
end pavilions under copper and glass roofs, and low wings with skylit roofs between; behind it, under a glass roof, the
museum street, and beyond that the white extension along the lake. No heights are published: the wing cornice (16 m),
the central attic (21.5 m) and the pavilion cornices (17 m) are scaled from the entrance photograph by the central
block's mapped width (35.6 m); the roofs (central to 27 m, its lantern to 29 m, pavilions to 23 m), the museum street
(18 m) and the extension (20 m) are estimates. Places of the pavilions, central block and skylights are read from the
imagery, moved back by the lean of the photographed roofs (about 9 m west and 5 m south) onto the mapped outline.
`along` runs east-north-east along the garden front (bearing 82.3) from the west pavilion to the east one; `out` runs
south-south-east, towards the garden: the wings' front is at out = 26.1, the old building's back at out = -15.6, the
extension's lake front at out = -26 (east end) to -42 (middle).
"""


def draw(h):
    s = h.site(82.3, 55.68876, 12.57837)
    part = h.part
    p = []
    # The old building: the back range behind the whole front, then the two front wings either side of the centre.
    p.append(part(s.box(-72.2, 71.3, -15.6, 0), 0, 16.0))
    p.append(part(s.box(-70, 69, -14, -2), 16.0, 18.5, 2.5, 'gabled'))
    for a0, a1 in ((-53.3, -18.2), (17.4, 52.0)):
        p.append(part(s.box(a0, a1, 0, 26.1), 0, 16.0))
        p.append(part(s.box(a0 + 1, a1 - 1, 4, 22), 16.0, 19.0, 3.0, 'gabled'))
    # The end pavilions, a little forward of the wings, under copper and glass roofs.
    for a0, a1 in ((-72.2, -53.3), (52.0, 71.3)):
        p.append(part(s.box(a0, a1, -6, 31.3), 0, 17.0))
        p.append(part(s.box(a0 + 0.5, a1 - 0.5, -5.5, 30.8), 17.0, 23.0, 6.0, 'hipped'))
    # The central block: the triumphal arch front, its attic, the copper hipped roof and the glazed lantern on it.
    p.append(part(s.box(-18.2, 17.4, -12, 32.8), 0, 21.5))
    p.append(part(s.box(-17.7, 16.9, -11.5, 32.3), 21.5, 27.0, 5.5, 'hipped'))
    p.append(part(s.box(-6.5, 6.5, -8, 4), 25.0, 29.0, 2.5, 'pyramidal'))
    # The museum street: the glass-roofed hall along the back of the old building.
    p.append(part(s.box(-71.9, 70.1, -23, -15.6), 0, 18.0))
    # The extension, its lake front running due west, not square to the old building; longer at both ends.
    ext = [(70.1, -23), (70.1, -15.7), (79.8, -15.8), (79.9, -22.0), (91.0, -22.0), (91.0, -26.0), (26.4, -35.0),
           (-24.0, -42.0), (-24.6, -37.7), (-25.0, -34.7), (-83.8, -34.6), (-83.8, -30.4), (-71.8, -26.8), (-71.8, -23)]
    p.append(part(s.ring(ext), 0, 20.0))
    # Its roof lights: long white boxes, seen in the imagery.
    for a0, a1, o0, o1 in ((-76, -53, -31, -25), (-48, -26, -32, -25), (-19, 15, -36, -31), (-19, 15, -30, -25),
                           (22, 47, -31, -25), (56, 69, -28, -24.5), (71, 84, -26.5, -23.5)):
        p.append(part(s.box(a0, a1, o0, o1), 20.0, 22.0, 2.0, 'gabled'))
    # The ground it covers, as OpenStreetMap outlines it.
    outline = [(-72.1, 31.2), (-53.3, 31.3), (-53.3, 26.1), (-18.2, 26.1), (-18.2, 32.8), (17.4, 32.8), (17.4, 26.1),
               (52.0, 26.0), (52.0, 31.3), (71.3, 31.4), (71.3, -7.5), (70.2, -7.5), (70.1, -15.7), (79.8, -15.8),
               (79.9, -22.0), (91.0, -22.0), (91.0, -26.0), (26.4, -35.0), (-24.0, -42.0), (-24.6, -37.7),
               (-25.0, -34.7), (-83.8, -34.6), (-83.8, -30.4), (-71.8, -26.8), (-71.9, -15.5), (-71.2, -12.8),
               (-72.2, -7.3)]
    # Its mark: the garden front, the arched centre under its attic and roof between the low wings and pavilions.
    mark = ['....###....',
            '...#####...',
            '##.##.##.##',
            '#####.#####',
            '####...####',
            '#.##...##.#',
            '###########']
    # Seen from the museum garden and Solvgade: the camera looks north-north-west at the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 352, 'g': mark}
