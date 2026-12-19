"""John Hansard Gallery: the south building of Studio 144, Guildhall Square, Southampton (Howells, arts buildings, with
CZWG, residential; completed 2017, gallery open 2018).

Studio 144 is two new buildings either side of Guildhall Place, the walk from Guildhall Square east to Andrews Park.
Howells' project page puts the theatre (now MAST Mayflower Studios) in the north building and the visual arts
(the gallery and City Eye) in the south one; this file draws only the south building. The record's pin is on the
north building, about 35 m north of the gallery.

Sources: CZWG's and Howells' project pages and their photographs (the two portals from Guildhall Square, the
gallery's portal from the north-west, Guildhall Place from the park, the tower from Andrews Park), Bing and Esri
aerial imagery, and OpenStreetMap's outlines of the plots (142, 140 and 138 Above Bar Street), whose extent matches
the aerial view within a few metres. Nothing here is a published dimension except the plan, which is read off the
aerial view: every height is an estimate counted in storeys from the photographs (about 3.1 m a storey):
  - the arts base, five storeys along Guildhall Place and the park, about 17 m; the limestone portal at the north-west
    corner on the square, about 18 m;
  - a two-storey frontage on Above Bar Street south of the portal, its roof planted, about 10 m;
  - the flats above, in terracotta, stepping up from the square towards the park: about 28 m behind the portal (a terrace one storey lower beside it),
    about 34 m in the middle, and a twelve-storey tower at the south-east corner, about 38 m, with a plant room on top;
  - a lower wing south of the tower with a roof terrace, about 20 m (least certain).
`along` runs north (up Above Bar Street), `out` runs east (towards the park); the pin is the frame's origin.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def box(x0, x1, y0, y1):          # x east, y north, in metres from the pin
        return s.box(y0, y1, x0, x1)

    def ring(pts):
        return s.ring([(y, x) for x, y in pts])

    p = []
    # The arts base: one five-storey block from the walk to the south end, east of the Above Bar frontage.
    base = [(-21.8, -13.3), (19.3, -13.3), (18.3, -38.0), (17.1, -52.8), (14.6, -55.0), (14.6, -59.1), (-2.4, -59.1),
            (-2.4, -54.0), (-11.0, -54.0), (-11.0, -27.7), (-21.8, -27.7)]
    p.append(part(ring(base), 0, 17.0))
    # The limestone portal at the corner on Guildhall Square, a little above the rest.
    p.append(part(box(-21.8, -8.0, -27.7, -13.3), 0, 18.0))
    # The two-storey frontage on Above Bar Street, its roof edged with planters.
    p.append(part(ring([(-21.8, -27.7), (-11.0, -27.7), (-11.0, -54.0), (-16.0, -54.0), (-20.5, -34.0)]), 0, 10.0))
    # The flats, stepping up from the square towards the park.
    p.append(part(box(-15.2, -10.2, -34.2, -25.2), 17.0, 28.0))
    p.append(part(box(-10.2, -3.0, -34.2, -25.2), 17.0, 25.0))      # one storey lower, its roof a terrace
    p.append(part(box(-2.1, 11.8, -38.0, -30.2), 17.0, 34.0))
    p.append(part(box(4.0, 8.0, -37.0, -34.0), 34.0, 36.5))         # the stair and lift head on it
    p.append(part(ring([(0.75, -38.0), (18.3, -38.0), (17.3, -52.8), (0.75, -52.8)]), 17.0, 38.0))
    p.append(part(box(5.5, 11.5, -48.0, -42.0), 38.0, 41.0))
    # The lower wing south of the tower, with its roof terrace.
    p.append(part(ring([(-2.4, -52.8), (17.3, -52.8), (14.6, -55.0), (14.6, -59.1), (-2.4, -59.1)]), 17.0, 20.0))

    outline = [(-21.8, -13.3), (19.3, -13.3), (18.3, -38.0), (17.1, -52.8), (14.6, -55.0), (14.6, -59.1), (-2.4, -59.1),
               (-2.4, -54.0), (-16.0, -54.0), (-20.5, -34.0), (-21.8, -27.7)]
    # Its mark: the gallery's portal on the square, the flats stepping up behind it to the tower.
    mark = ['........###',
            '......#####',
            '....#######',
            '....#######',
            '######.####',
            '#....#.####',
            '#....#.####',
            '#....#.####',
            '#....#.####',
            '#....#.####',
            '###########']
    # Seen from Guildhall Square, as in the photographs: the camera looks south-east at the portal and the flats.
    return {'o': [ring(outline)], 'p': p, 'v': 115, 'g': mark}
