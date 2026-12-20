"""UGM Maribor Art Gallery (Umetnostna galerija Maribor), Strossmayerjeva ulica 6, on the corner of Strossmayerjeva and
Oroznova streets, Maribor. Rebuilt for the gallery by Sasa Dev, 1951 to 1954, from a former monastery property, a
coffee substitute factory and a city palace with a Neo-Renaissance front on Strossmayerjeva ulica.

The record is an organisation, a public gallery; it stands for its seat at the address it gives, where the gallery has
been since it opened in 1954 (gallery history page; Open House Slovenia, odprtehiseslovenije.org). OpenStreetMap puts
the gallery node at the pin, on the pavilion (way 158684470, Strossmayerjeva 6) and maps the corner block beside it as
way 102957977 (Oroznova 11). Seen from Strossmayerjeva ulica (photographs on the Open House Slovenia page, 2024, and
archive views of July 1951): on the left, at the corner, a two-storey yellow palace with a hipped tile roof; in the
middle, a paved forecourt closed at the back by a low arcaded link with a terrace on top; on the right, set back, the
pavilion: a tall block with a slate mansard tower over a big arched window, and beside it a part with an arched
entrance and a red hipped roof. The aerial view (Esri World Imagery) shows the same: a hipped roof on the corner
block, a flat grey roof on the link, a grey mansard at the pavilion's north-west corner and red roof over the rest.

Plan positions are the two mapped outlines (government survey geometry, GURS), which match the aerial view. Published:
nothing on heights. Estimated from the photographs: the corner palace eaves 11 m, ridge 16 m; the link 8 m, flat; the
pavilion eaves 11.5 m with a hipped roof to 15 m, the mansard tower 19 m. The older wings south of the pavilion, on
the Koroska cesta side, are left out: no source shows which of them the gallery uses.

`along` runs north-north-east (bearing 10), with Strossmayerjeva ulica; `out` runs east-south-east, so the street
fronts face out < 0 and Gospejna ulica is behind, at out = 10. The origin is the pin, on the pavilion.
"""


def draw(h):
    s = h.site(10)
    P = h.part
    palace = [(15.2, -18.5), (30.2, -18.5), (30.1, 10.3), (15.2, 10.3)]
    parts = [
        # the corner palace: two tall storeys, hipped tile roof
        P(s.ring(palace), 0, 16, 5, 'hipped'),
        # the arcaded link at the back of the forecourt, terrace on top
        P(s.box(4.0, 15.2, -0.4, 10.2), 0, 8),
        # the pavilion: the main body under a red hipped roof
        P(s.ring([(4.0, -0.4), (4.1, 10.0), (-13.1, 10.1), (-13.1, 3.2), (-13.4, -5.3), (-5.4, -5.0), (4.1, -5.1)]),
          0, 15, 3.5, 'hipped'),
        # its tower at the north-west corner, slate mansard over the arched window
        P(s.box(-4.5, 4.1, -5.1, 2.0), 0, 19, 6, 'mansard'),
    ]
    o = [
        s.ring([(4.0, -0.4), (15.2, -0.3), (15.2, -18.5), (30.2, -18.5), (30.1, 10.3), (4.1, 10.0)]),
        s.ring([(4.0, -0.4), (4.1, 10.0), (-13.1, 10.1), (-13.1, 3.2), (-13.4, -5.3), (-5.4, -5.0), (4.1, -5.1)]),
    ]
    g = [
        '.........#.',
        '........###',
        '........###',
        '..#.....###',
        '.###....###',
        '#####...###',
        '#####...###',
        '#####..####',
        '#####..####',
        '#####.#####',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 100, 'g': g}
