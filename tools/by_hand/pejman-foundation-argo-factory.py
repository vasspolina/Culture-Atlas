"""Argo Factory, Pejman Foundation, No. 6 Behdasht Alley off Taghavi Street, Tehran (brewery of the early 1920s;
converted by Ahmadreza Schricker Architecture North, ASA North, 2017-2020).

Sources: the drawings and photographs published by Dezeen (8 May 2022: ground-floor and roof plans, two long sections,
the rooftop view from the south with the chimney behind), the Wikipedia article (galleries 8.5 m high, ceilings up to
15 m, five concrete roofs that float about 50 cm above the brick walls, modelled on Tehran's hipped metal roofs), Esri
World Imagery at the alley, and the OpenStreetMap museum node "Argo Factory", which stands at the building's north
end. OpenStreetMap maps no building here.

The building is a brick block about 38 m long and 17 m deep with its long east face on Behdasht Alley: from south to
north a capsule-shaped stair tower, the big gallery under the largest hipped roof, the main hall (a strip of hipped
roof on its west side, the rest a low flat roof with skylights), and at the north end the chimney block, taller, with
the observation deck round the old brick chimney, between a strip roof to the west and a small hipped roof to the
north-east. Plan dimensions are scaled from the published plan (its length set to the 38 m the aerial view shows);
heights are scaled from the sections (people for scale) against the published 15 m ceiling: all estimates. The
chimney's place matches the dark square in the aerial image.

`along` runs north up the alley from the OpenStreetMap node (bearing 358), `out` runs east towards the alley; the
building runs from along = -37.5 to 0.5 and from out = -12.3 (west wall) to 5.0 (alley face).
"""


def draw(h):
    s = h.site(358, 35.6993348, 51.4215875)
    part = h.part
    S, W = -37.5, -12.3          # south end, west wall

    def box(a0, a1, o0, o1):
        return s.box(S + a0, S + a1, W + o0, W + o1)

    p = []
    # The stair tower at the south end: a capsule about 4 m wide, two storeys.
    p.append(part(box(0.3, 4.4, 2.0, 13.4), 0, 7.5))
    p.append(part(s.circle(S + 2.35, W + 2.0, 2.05, 16), 0, 7.5))
    p.append(part(s.circle(S + 2.35, W + 13.4, 2.05, 16), 0, 7.5))
    # The big gallery: brick walls to 10.5 m, the largest hipped concrete roof floating above them.
    p.append(part(box(4.6, 18.2, 0, 17.3), 0, 10.5))
    p.append(part(box(4.8, 18.0, 0.2, 15.8), 10.5, 13.2, 2.2, 'hipped'))
    # The main hall: walls to 11 m; a strip of hipped roof along the west side, a flat roof with skylights beside it.
    p.append(part(box(18.2, 27.2, 0, 17.3), 0, 9.0))
    p.append(part(box(18.2, 27.2, 0, 5.2), 9.0, 11.5))
    p.append(part(box(18.5, 26.9, 0.2, 5.0), 11.5, 14.5, 2.6, 'hipped'))
    # North end, west strip: a long low hipped roof over the library.
    p.append(part(box(27.2, 38.0, 0, 4.6), 0, 11.0))
    p.append(part(box(27.4, 37.9, 0.2, 4.4), 11.0, 12.8, 1.6, 'hipped'))
    # The chimney block: brick walls to 15.5 m with the observation deck on top, the old chimney rising through it.
    p.append(part(box(27.2, 33.2, 4.6, 17.3), 0, 15.5))
    p.append(part(box(27.4, 32.0, 4.8, 9.6), 15.5, 17.5, 1.6, 'hipped'))
    p.append(part(s.circle(S + 30.3, W + 12.2, 1.3, 16), 15.5, 22.0))
    p.append(part(s.circle(S + 30.3, W + 12.2, 1.0, 16), 22.0, 23.5, 1.5, 'cone'))
    # The north-east corner: a small block under its own hipped roof.
    p.append(part(box(33.2, 38.0, 4.6, 17.3), 0, 11.0))
    p.append(part(box(33.4, 37.9, 4.8, 16.0), 11.0, 12.6, 1.4, 'hipped'))

    o = box(0, 38.0, 0, 17.3)
    # The mark: the rooftop view, three floating hipped roofs and the chimney standing above them.
    mark = ['.......#...',
            '.......#...',
            '.......#...',
            '......###..',
            '..###.###..',
            '.#####.##.#',
            '###########',
            '###########',
            '###########']
    # Seen as in the published rooftop photograph: from the south, looking north over the big roof to the chimney.
    return {'o': [o], 'p': p, 'v': 350, 'g': mark}
