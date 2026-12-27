"""Nike Art Gallery, Lekki, Lagos (opened September 2009, says the atlas record).

From a photograph of the short front (discoverwalks.com, "Nike art gallery" bus in front of the white building), views
of the atrium (Tripadvisor, Flickr) and satellite pictures of several dates (Esri). The photograph shows a white block
with relief panels, a top storey that stands out past the walls below, and a tiled roof whose ends are clipped, so the
front's upper corners slope. The satellite pictures show one tiled roof with its ridge running east to west, a narrow
shed along the west side and awnings over the yard on the east.

Measured: the outline, OpenStreetMap's (29.6 by 21.5 m), which matches the satellite roof. 20 m is OpenStreetMap's height.
Estimated: how that height divides between storeys, eaves and roof, how far the top storey stands out, the shed's height.
That the front in the photograph is the east one, towards Nike Art Gallery Road, is inferred: the awnings and the gate's
road are on that side. `along` runs east along the ridge, `out` runs south.
"""


def draw(h):
    s = h.site(90, 6.43152, 3.481894)
    part = h.part
    p = [
        part(s.box(-14.0, 13.4, -9.8, 9.8), 0, 11.6),                      # the walls, set back under the top storey
        part(s.box(-15.2, 14.4, -10.8, 10.8), 11.6, 20.0, 5.6, 'half-hipped'),   # the top storey and the clipped roof
        part(s.box(13.4, 14.0, -9.8, -7.6), 0, 11.6),                      # piers between the front's relief panels
        part(s.box(13.4, 14.0, -5.0, -3.8), 0, 11.6),
        part(s.box(13.4, 14.0, -0.6, 0.6), 0, 11.6),
        part(s.box(13.4, 14.0, 3.8, 5.0), 0, 11.6),
        part(s.box(13.4, 14.0, 7.6, 9.8), 0, 11.6),
        part(s.box(-22.0, -18.6, -1.5, 16.0), 0, 3.2),                     # the shed along the west wall
    ]
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '.#..#.#..#.',
            '.#########.',
            '.#.#####.#.',
            '.#########.',
            '.####.####.']
    return {'o': [s.box(-15.2, 14.4, -10.8, 10.8)], 'p': p, 'v': 270, 'g': mark}
