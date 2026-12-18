"""Sala Sao Paulo, in the Estacao Julio Prestes, Sao Paulo (station by Christiano Stockler das Neves, 1926 to 1938, for
the Estrada de Ferro Sorocabana; concert hall fitted into its central hall by Nelson Dupre, 1997 to 1999).

OpenStreetMap outlines the station (way 51414740, named Sala Sao Paulo) and gives it one height, 23.7 m, with no clock
tower. Its outline is kept here as the ground. The heights and the parts come from photographs (Wikimedia Commons: the
long colonnaded front on the Praca Julio Prestes with the tower at its south end, 1940s and recent; the tower seen
square-on from the Avenida Duque de Caxias, with the curved south front to its right) and from Esri satellite imagery,
which shows the roofs: the concert hall's pale flat roof standing above a ring of tiled hipped wings, two glazed
pyramid courts at its ends, and a fan of roofs over the curved south end.
Published: the hall's interior rises to about 24 m (the movable ceiling to 25 m); the building covers 25,000 m2 of
floor. Estimated: the hall's roof (30 m), the wings (walls to about 22 m, attic 23.7 m as mapped, tiled roofs to 25 to
26 m), the end pavilions and their crests (27 and 29.5 m), and the tower (about 10 m square, clock stage 35 to 44 m,
dome from 55 m, lantern top about 65 m), all scaled from the photographs; no published height for the tower was found.
The low arched CPTM entrance pavilion beyond the north end, signed Estacao Julio Prestes, is a separate building and is
left out.
`along` runs north-north-west (326 degrees) down the main front from the corner by the tower to the north end; `out`
runs east-north-east from that front, across the building to the side facing the railway yards (out = 57.8).
"""

OUTLINE = [[-46.6399302, -23.5336263], [-46.6392689, -23.5345126], [-46.6392852, -23.5347559],
           [-46.6392866, -23.534777], [-46.6393051, -23.5348001], [-46.6393183, -23.5347922],
           [-46.6393285, -23.5348], [-46.6393528, -23.5348171], [-46.6393762, -23.5348286],
           [-46.6394007, -23.5348353], [-46.6394278, -23.5348385], [-46.6394422, -23.534841],
           [-46.6394441, -23.5348543], [-46.6396588, -23.53484], [-46.639658, -23.5348247],
           [-46.6396829, -23.5348194], [-46.6397104, -23.5348087], [-46.6397423, -23.5347879],
           [-46.6397708, -23.5347632], [-46.6397793, -23.5347669], [-46.6397981, -23.5347676],
           [-46.6398182, -23.5347619], [-46.6398354, -23.5347502], [-46.6398431, -23.5347408],
           [-46.6398484, -23.5347309], [-46.6398487, -23.534713], [-46.6398467, -23.5346975],
           [-46.6398407, -23.5346876], [-46.6398299, -23.5346779], [-46.6404018, -23.5339176],
           [-46.6403872, -23.5339086], [-46.639941, -23.533633], [-46.6399302, -23.5336263]]


def draw(h):
    # The frame's origin is the mapped corner where the straight front meets the tower.
    s = h.site(326, -23.5346779, -46.6398299)
    part = h.part
    p = []
    # The main front on the Praca Julio Prestes: the colonnade wing between two pavilions.
    p.append(part(s.box(21, 88, 0, 17), 0, 26.0, 4.0, 'hipped'))
    for a0, a1 in ((4, 21), (88, 102.8)):
        p.append(part(s.box(a0, a1, 0, 18), 0, 27.0))
        m = (a0 + a1) / 2
        p.append(part(s.box(m - 3, m + 3, 0, 3), 27.0, 29.5))
    # The concert hall, in the old central hall, standing above the wings around it.
    p.append(part(s.box(34, 92, 17, 47), 0, 30.0, 1.5, 'hipped'))
    # The rear wing on the railway side, and the cross wings closing the ring at both ends.
    p.append(part(s.box(34, 92, 47, 57.8), 0, 25.0, 3.5, 'hipped'))
    p.append(part(s.box(92, 102.8, 44, 57.8), 0, 25.0, 3.5, 'hipped'))
    p.append(part(s.box(92, 102.8, 18, 44), 0, 20.0))
    p.append(part(s.box(93.5, 101.5, 23, 39), 20.0, 25.0, 5.0, 'pyramidal'))
    p.append(part(s.box(21, 34, 18, 46), 0, 20.0))
    p.append(part(s.box(23, 33, 23, 41), 20.0, 25.0, 5.0, 'pyramidal'))
    p.append(part(s.box(21, 34, 46, 57.8), 0, 25.0, 3.5, 'hipped'))
    p.append(part(s.box(4, 21, 18, 57.8), 0, 25.0, 3.5, 'hipped'))
    # The foyer behind the tower, under a glass roof, between the cross wing and the curved south end.
    p.append(part(s.ring([(-12.6, 0), (4, 0), (4, 57.8), (-16.8, 57.8)]), 0, 22.0))
    # The curved south front on the Rua Maua: a half-round of wings, roofed in a ring, with a raised roof at its middle.
    p.append(part(s.arc(-10, 29, 0.5, 30, 100, 265, n=30), 0, 22.0))
    p.append(part(s.arc(-10, 29, 18, 28.5, 100, 265, n=30), 22.0, 24.5))
    p.append(part(s.box(-18, -4, 23, 36), 0, 26.0, 4.0, 'hipped'))
    # The clock tower at the south end of the front, on the axis of the Avenida Duque de Caxias.
    p.append(part(s.box(-11, -1, -5, 5), 0, 35.0))
    p.append(part(s.box(-11.6, -0.4, -5.6, 5.6), 35.0, 44.0))
    p.append(part(s.box(-10.4, -1.6, -4.4, 4.4), 44.0, 51.0))
    p.append(part(s.circle(-6, 0, 4.0, n=8), 51.0, 55.0))
    p.append(part(s.circle(-6, 0, 3.7), 55.0, 61.0, 6.0, 'dome'))
    p.append(part(s.circle(-6, 0, 1.3, n=8), 61.0, 65.0, 1.5, 'dome'))
    # Its mark: the colonnaded front with its crested pavilion, and the domed clock tower.
    mark = ['........#..',
            '.......###.',
            '.......#.#.',
            '.......###.',
            '.......###.',
            '##.....###.',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Praca Julio Prestes, looking east-north-east at the long front, the tower to the right.
    return {'o': [OUTLINE], 'p': p, 'v': 60, 'g': mark}
