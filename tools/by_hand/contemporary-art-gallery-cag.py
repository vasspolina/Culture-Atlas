"""Contemporary Art Gallery (CAG), 555 Nelson Street, Vancouver: the gallery holds the two-storey base of the Mondrian,
a residential complex on the west side of Richards Street between Nelson and Smithe Streets (Rafii Architects for Bosa
Properties, Mondrian I 2001 and Mondrian II 2002). The gallery space is owned by the City of Vancouver and opened here
in 2001.

The complex is two cream-coloured towers on Richards Street with rows of townhouses between and beyond them: Mondrian I
(989 Richards) at the Nelson end, above the gallery, and the taller Mondrian II (969 Richards) towards Smithe. Each
tower is a plain shaft whose corners step back near the top, with a central bay running through the depth of the tower
under a barrel roof whose arched ends stand above the wings. The townhouses are two tiers of two-storey homes along
Richards; behind them, between the towers, is a garden on the podium roof. Sources: Rafii Architects' and Bosa
Properties' project pages (two photographs from Bosa: the towers from across Richards Street, and the crown of a tower),
Scott Massey's 2009 photograph of the gallery front on Nelson Street (Wikimedia Commons, "Contemporary Art Gallery
Vancouver Exterior.jpg"), Esri World Imagery for the barrel roofs, and the OpenStreetMap outline and tower footprints.

Published: Mondrian II 87.2 m (286 ft, Skyscraperpage, roof height) and 30 storeys; Mondrian I 20 to 22 storeys,
64.3 m as OpenStreetMap gives it. Taken as the tops of the arched crowns. Plan positions are the mapped ones (outline:
103 m along Richards, 33 m deep to the lane; tower footprints 20 x 26 m and 22.5 x 26 m). Estimated from the
photographs: the gallery base 8.5 m along the whole Nelson frontage; the townhouses 12 m with raised bays to 13.5 m (the
mapping's 9.6 m is too low for four storeys); the garden podium 4.5 m; the step-backs and crowns of each tower, read by
counting floors (I: shaft to 56 m, wings to 59 m, crown 64.3 m; II: shaft to 65 m, upper shaft to 80 m, wings to 83.5 m,
crown 87.2 m); arched roofs 3.3 and 3.7 m high.

`along` runs north-east along Richards Street (bearing 44) from the corner of Nelson and Richards; `out` runs south-east
towards Richards, so the Richards Street front is at out = 0, the lane at out = -33 and Nelson Street at along = 0. The
pin stands on Mondrian I, over the gallery.
"""


def draw(h):
    s = h.site(44, 49.278161, -123.121071)
    part = h.part
    outline = s.ring([
        (0.0, -33.1), (0.0, 0.0), (58.0, 0.3), (57.9, 2.0), (80.4, 1.8), (80.4, 0.0), (103.3, 0.0), (103.4, -32.2),
        (80.3, -32.3), (80.3, -24.1), (55.1, -24.2), (55.2, -32.5), (27.5, -32.5), (27.5, -26.0), (18.2, -25.9),
        (18.2, -32.9)])
    p = []
    # The podium under the garden, on the whole outline.
    p.append(part(outline, 0, 4.5))
    # The gallery: two tall storeys along the whole Nelson Street front, under Mondrian I.
    p.append(part(s.ring([(0.0, -33.1), (0.0, 0.0), (22.9, 0.0), (22.9, -25.9), (18.2, -25.9), (18.2, -32.9)]), 0, 8.5))
    # Townhouses along Richards Street, between the towers and beyond Mondrian II, with raised bays.
    for a0, a1 in ((22.9, 57.9), (80.4, 103.3)):
        p.append(part(s.box(a0, a1, -9.2, 0.0), 0, 12.0))
    for a0, a1 in ((26.0, 31.0), (35.5, 40.5), (45.0, 50.0), (84.0, 89.0), (94.0, 99.0)):
        p.append(part(s.box(a0, a1, -9.2, 0.0), 12.0, 13.5))

    def tower(a0, a1, o0, o1, steps, bay, crown, rise):
        """A shaft stepping back by the insets given, and its central barrel-roofed bay."""
        for inset, lo, hi in steps:
            p.append(part(s.box(a0 + inset, a1 - inset, o0 + inset, o1 - inset), lo, hi))
        mid = (a0 + a1) / 2
        p.append(part(s.box(mid - bay / 2, mid + bay / 2, o0 + 0.5, o1 - 0.5), steps[0][2], crown, rise, 'round'))

    # Mondrian I, at the Nelson end.
    tower(2.8, 22.9, -25.9, 0.0, [(0.0, 0, 56.0), (1.5, 56.0, 59.0)], 10.0, 64.3, 3.3)
    # Mondrian II, towards Smithe Street.
    tower(57.8, 80.4, -24.2, 2.0, [(0.0, 0, 65.0), (1.0, 65.0, 80.0), (2.5, 80.0, 83.5)], 10.2, 87.2, 3.7)
    return {
        'o': [outline],
        'p': p,
        'v': 20,
        'g': [
            '........#..',
            '.......###.',
            '.......###.',
            '..#....###.',
            '.###...###.',
            '.###...###.',
            '.###...###.',
            '.###.#.###.',
            '.#########.',
            '.#########.',
            '###########',
        ],
    }
