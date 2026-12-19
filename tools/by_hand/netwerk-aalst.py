"""Netwerk Aalst (NW since 2024), Houtkaai 15, Aalst: a former textile factory on the right bank of the Dender.

The building that the arts centre has used since the 1980s. It was renovated from late 2022 and reopened as NW on
22 March 2024 (VRT); no source found names the architect. The building stands between the Houtkaai lane (to the NNW)
and a yard (to the SSE), from Josse Ringoirkaai on the quay to Korte Moutstraat.

Sources: OpenStreetMap ways 944964709 (named Netwerk Aalst, the western 25.6 m) and 944964774 (the eastern part, with
no name). Together they make the one block that the orthophotos show. The Flemish winter orthophotos of 2022 and 2026
and the summer one of 2012 (geo.api.vlaanderen.be, OMW) show the same massing before and after the renovation. The
Commons photograph "Center for Contemporary Art in Aalst building.JPG" (2009) shows the two-storey grey facade on the
Houtkaai lane, with a glazed ground floor and a white west end with tall windows. Heights come from the Flemish
height model DHMV II (DSM and DTM, 1 m, flown 2013-15), sampled every 2 m: ground at 8.05 m; the main roof at
about 9.2 m above it; a strip along the lane side of the eastern half and the east end block at about 14 m. The roof
shapes on those two raised parts (a long gabled strip, a hipped end) are read from the orthophotos, and their eaves
are estimates. The skylight box on the western roof is the raised strip in the 2012 orthophoto and the model.

`along` runs WSW to ENE (bearing 61.2) along the Houtkaai facade from the pin; `out` runs SSE, square to it. The
lane facade is at out = -9.4 and the yard facade at out = 9.4. The west end on the quay is at along = -12.7, and
the slanted east end on Korte Moutstraat runs from along = 41 to 44.7.
"""


def draw(h):
    s = h.site(61.2)
    part = h.part
    p = []
    # The whole block, as OpenStreetMap's two outlines together: two storeys under a flat roof.
    outline = s.ring([(-12.7, -9.4), (41.0, -9.4), (41.7, -8.8), (44.7, 9.4), (-12.7, 9.4)])
    p.append(part(outline, 0, 9.2))
    # A long skylight on the western roof.
    p.append(part(s.box(-6, 8, 3.5, 6.5), 9.2, 10.2))
    # The raised strip along the lane side of the eastern half, with a low gabled roof.
    p.append(part(s.box(13, 35, -9.4, -3.2), 0, 14.0, 1.6, 'gabled'))
    # The east end block on Korte Moutstraat, as high again, its roof hipped, the ridge square to the facade.
    p.append(part(s.ring([(35, -9.4), (41.0, -9.4), (41.7, -8.8), (44.7, 9.4), (35, 9.4)]), 0, 14.2, 2.0, 'hipped'))
    # Its mark: the lane facade as seen from the quay, the east end raised at the left, two rows of windows.
    mark = ['.##........',
            '######.....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#####.....#',
            '###########']
    # The camera looks SSE at the grey lane facade, a little from the quay, as in the photograph.
    return {'o': [outline], 'p': p, 'v': 145, 'g': mark}
