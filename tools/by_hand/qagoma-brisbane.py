"""QAGOMA, Queensland Art Gallery | Gallery of Modern Art, South Brisbane: the institution's two buildings on the river
at the Cultural Centre. The Queensland Art Gallery (Robin Gibson, the Cultural Centre's first stage, opened 1982) lies
between the Queensland Museum and the river by Melbourne Street; the Gallery of Modern Art (Architectus, Lindsay and
Kerry Clare, opened December 2006) stands on Kurilpa Point beyond the State Library.

From the views on Wikimedia Commons: "GOMA 2, Brisbane (32217409245).jpg" (GoMA from the river: a glazed box of four
or five storeys under a thin flat roof blade that overhangs it on every side), "Gallery of Modern Art (GOMA), Brisbane,
Australia, June 2009.jpg" (the Stanley Place side: the black box by the entrance under the blade), "Gallery of Modern
Art (right) and State Library of Queensland (left) from Kurilpa Bridge.JPG", "Queensland Art Gallery from Gallery of
Modern Art South Brisbane P1300574.jpg", "Brisbane Art Gallery Entrance-1 (15786039815).jpg" (Gibson's low concrete
front over its stepped plinth, a taller block behind) and "Queensland Art Gallery, Brisbane, 2023, 04.jpg" (the
Watermall under its louvred skylight); Esri World Imagery of both roofs (it sits about 5 m north-west of OpenStreetMap);
the Wikipedia articles (GoMA over 25,000 m2; QAG 4,700 m2 of display space, the Watermall dividing the galleries from
the public rooms). No heights are published. Estimated from the photographs and the storeys: GoMA's glazed box 19 m,
the roof blade 21 to 23 m with a shallow fall to its edges, the louvred lantern down its middle 24.5 m, the black
box 16 m; QAG's galleries 14 to 15 m, the Watermall 12.5 m under its skylight to 14.5 m, the entrance front 10 m, the
north wing with the pyramid skylight 8 m, the plinth and café terrace 4 to 5 m.

The ground: GoMA is OpenStreetMap's building (way 24228971) and its roof blade the roof outline around it (relation
19631850), which the imagery follows; the black box is read from the notch in that outline and the imagery. QAG is
OpenStreetMap's outline of the gallery (relation 7698202), cut back to the line where the Queensland Museum's drawing
(tools/by_hand/queensland-museum-brisbane.py, the Whale Mall at out = 52 in its frame) ends, so the two meet without
overlap; QAG is drawn in that same frame. Its division into galleries, Watermall and north wing is read from the roofs.
QAG frame (the museum's): `along` runs up Grey Street (bearing 328.6), `out` towards the river; QAG covers along -17 to
136, out 52 to 125. GoMA frame: `along` runs from its south-west end towards the river (bearing 49.3) from the
building's west corner, `out` runs towards Stanley Place; the box is 102.6 by 66.6 m.
"""


def draw(h):
    part = h.part
    p = []
    rings = []

    # --- Queensland Art Gallery, in the Queensland Museum's frame ---
    q = h.site(328.6, -27.473378, 153.018087)
    box = q.box
    # The south end on the Melbourne Street forecourt: the stepped plinth and the low entrance front.
    p.append(part(box(-16.8, -6, 52, 92.5), 0, 4.0))
    p.append(part(box(-6, 10, 52, 95), 0, 10.0))
    p.append(part(q.ring([(-6, 95), (10, 95), (10, 121.1), (-0.1, 121.1), (-0.1, 125.4), (-6, 125.4)]), 0, 5.0))
    # The galleries on the museum side, the Watermall with its louvred skylight, the galleries on the river side.
    p.append(part(box(10, 97, 52, 80), 0, 15.0))
    p.append(part(box(10, 97, 80, 95), 0, 12.5))
    p.append(part(box(15, 94, 83, 92), 12.5, 14.5, 2.0, 'gabled'))
    p.append(part(box(10, 97, 95, 121.1), 0, 14.0))
    p.append(part(box(79, 97, 121.1, 122.6), 0, 14.0))
    # Plant rooms and the taller block over the entrance.
    p.append(part(box(90, 99, 80, 90), 12.5, 17.0))
    p.append(part(box(4, 13, 100, 108), 14.0, 16.5))
    p.append(part(box(12, 40, 56, 76), 15.0, 17.5))
    # The north wing towards the State Library: low terraces round the pyramid skylight, by the curved pool.
    curve = [(136.2, 85.3), (129.8, 82.3), (126.0, 80.7), (122.1, 79.8), (116.9, 79.1), (112.9, 79.1), (108.2, 79.4),
             (103.3, 80.2), (99.4, 81.1), (97.1, 82.5)]
    p.append(part(q.ring([(97, 52), (124.1, 52), (136.2, 52)] + curve), 0, 8.0))
    p.append(part(box(121, 129, 58, 66), 8.0, 11.0, 3.0, 'pyramidal'))
    qag = [(-16.8, 52), (136.2, 52)] + curve + [(97.0, 122.6), (79.0, 122.6), (79.0, 121.1), (12.3, 121.1),
                                                (12.3, 125.4), (-0.1, 125.4), (-0.1, 122.6), (-6.0, 122.6),
                                                (-6.0, 92.5), (-16.8, 92.5)]
    rings.append(q.ring(qag))

    # --- Gallery of Modern Art ---
    g = h.site(49.3, -27.4706181, 153.0164963)
    box = g.box
    # The glazed box, and the black box by the entrance that pushes out past the blade on Stanley Place.
    p.append(part(box(0, 102.6, 0, 66.6), 0, 19.0))
    p.append(part(box(-4.6, 16.9, 55, 77.5), 0, 16.0))
    # Columns hold the blade over a gap above the box: four corner posts stand for them.
    for a, o in ((1, 1), (101, 1), (101, 65), (1, 65)):
        p.append(part(box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), 19.0, 21.0))
    # The roof blade, as OpenStreetMap outlines it, falling a little to its thin edges; the lantern down its middle
    # and the glazed skylight at its river end.
    blade = [(-8.1, -8.2), (110.8, -8.1), (110.8, 74.7), (16.9, 74.7), (16.9, 77.5), (-4.6, 77.5), (-4.6, 74.6),
             (-8.1, 74.7)]
    p.append(part(g.ring(blade), 21.0, 22.0))
    p.append(part(box(-2, 105, -2, 69), 22.0, 23.0, 1.0, 'hipped'))
    p.append(part(box(22, 80, 26, 38), 23.0, 24.5))
    p.append(part(box(80, 92, 22, 36), 22.8, 23.6))
    rings.append(g.ring([(0, 0), (102.6, 0), (102.6, 66.6), (16.9, 66.6), (16.9, 77.5), (-4.6, 77.5), (-4.6, 55),
                         (0, 55)]))

    # Its mark: GoMA, the thin roof blade overhanging the glazed box with its slabs, the black box at the foot.
    mark = ['###########',
            '.#.......#.',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###.#.#.#..',
            '###.#.#.#..',
            '###########']
    # Seen from the river, as in the photographs: the camera looks south-west at GoMA's river end and Gibson's river front.
    return {'o': rings, 'p': p, 'v': 235, 'g': mark}
