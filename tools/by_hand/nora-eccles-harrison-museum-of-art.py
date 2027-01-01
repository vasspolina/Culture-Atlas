"""Nora Eccles Harrison Museum of Art, 650 North 1100 East, Logan, Utah (Utah State University).

Two flat-roofed boxes side by side at the north-west corner of the university's fine arts complex: the brick museum of
1982 by Edward Larrabee Barnes, with one corner drawn out to a point, and against its west side the grey metal box that
Sparano + Mooney Architecture added in 2018, glazed at the ground, with the entrance and the museum's name on its north
end. The Chase Fine Arts Center, which the brick box adjoins on the south and east, and the Wanlass Center further south
are other buildings of the university and are not drawn.
Sources: OpenStreetMap relation 17756667 (the museum's own outline, named). The 2016 laser survey of Cache County (USGS
3DEP): the brick box, 11.5 m above the survey's low point and about 10.4 above the pavement on its west. Esri aerial,
which shows the addition's white roof. Photographs of the addition from the north-west and west, with the lettering
(Utah State University's own pages, The Plan, Modlar, Bow Bridge).
Measured: brick box 10.4. Read from the photographs: the addition stands a little higher than the brick box, 10.9, in two
storeys (the survey predates it).
Left out: the recessed glass of the ground floor, the projecting window frame, roof machinery, lettering.

`along` runs east (bearing 90); `out` runs south.
"""


def draw(h):
    s = h.site(90, 41.7431, -111.806)
    old = [(-17.1, -27), (0.1, -26.5), (7, -33.2), (6.4, -3.5), (6.3, -2.2), (-17.1, -3.2)]
    new = [(-31.4, -27.4), (-17.1, -27), (-17.1, -5.3), (-31.9, -5.8)]
    p = [h.part(s.ring(old), 0, 10.4), h.part(s.ring(new), 0, 10.9)]
    o = [(-31.4, -27.4), (-17.1, -27), (0.1, -26.5), (7, -33.2), (6.4, -3.5), (6.3, -2.2), (-17.1, -3.2), (-17.1, -5.3), (-31.9, -5.8)]
    return {'o': [s.ring(o)], 'p': p, 'v': 135, 'g': [
        '######.....',
        '###########',
        '###########',
        '###.#######',
        '###########',
        '......#####',
        '......#####']}
