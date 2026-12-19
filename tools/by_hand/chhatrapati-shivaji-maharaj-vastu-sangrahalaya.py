"""Chhatrapati Shivaji Maharaj Vastu Sangrahalaya (Prince of Wales Museum of Western India), Fort, Mumbai
(George Wittet, foundation stone 1905, built 1909 to 1914, opened 1922).

OpenStreetMap (way 206808196) outlines the building well and gives it only "3 levels", no dome. Its outline is kept
here: a long three-storey block of 77.8 by 19.0 m with its front to the south-west, on the garden, a central block
22.5 m wide that projects 8.1 m to the front and carries the dome, a small entrance porch in front of that, and a rear
block 25.7 by 12.8 m behind the centre. The outline matches the garden's paths and the roofs on aerial imagery (Esri
World Imagery). The heights come from a photograph of the garden front (Wikimedia Commons, "Chhatrapati Shivaji Maharaj
Vastu Sangrahalaya.jpg"), scaled by the people and the ground-floor arches; no published heights were found, so all are
estimates: wings to the parapet 22 m, the central block 25 m, the corner towers 27.5 m under small domes, the dome's
drum to 30.5 m, the dome (about 19 m across, as the aerial image and the photograph both give) to 40 m and its finial
to 44.5 m. The pinnacles round the dome stand as four small domed turrets at the central block's corners.
Hornbill House to the south-east, joined to the museum's end by a narrow link, is the Bombay Natural History
Society's building and is left out.

`along` runs south-east along the garden front, from its north-west corner (OSM node 1, the origin); `out` runs
south-west, towards the garden: the front wall stands at out = 0 and the back wall at out = -19.0.
"""


def draw(h):
    s = h.site(129.35, 18.9270381, 72.8323161)
    part = h.part
    outline = [s.ring([(0, 0), (0, -19.0), (24.8, -19.0), (24.8, -31.8), (50.5, -31.8), (50.5, -19.0),
                       (77.8, -19.0), (77.8, 0), (50.5, 0), (50.5, 8.1), (44.2, 8.1), (44.2, 13.3), (34.7, 13.3),
                       (34.7, 8.1), (28.0, 8.1), (28.0, 0)])]
    p = []
    # The two wings and the rear block, three storeys to the parapet.
    p.append(part(s.box(0, 77.8, -19.0, 0), 0, 22.0))
    p.append(part(s.box(24.8, 50.5, -31.8, -19.0), 0, 22.0))
    # The central block, standing forward of the wings, under the dome.
    p.append(part(s.box(28.0, 50.5, -19.0, 8.1), 0, 25.0))
    # The entrance porch in front of it.
    p.append(part(s.box(34.7, 44.2, 8.1, 13.3), 0, 10.0))
    # The corner towers at the two ends of the front, with their small domes.
    for a0 in (0.0, 70.3):
        p.append(part(s.box(a0, a0 + 7.5, -7.5, 0), 0, 27.5))
        p.append(part(s.circle(a0 + 3.75, -3.75, 2.7, 24), 27.5, 29.0))
        p.append(part(s.circle(a0 + 3.75, -3.75, 2.6, 24), 29.0, 33.0, 4.0, 'dome'))
    # Domed turrets at the central block's corners, for the pinnacles round the dome.
    for a, o in ((29.6, 6.5), (48.9, 6.5), (29.6, -17.4), (48.9, -17.4)):
        p.append(part(s.circle(a, o, 1.5, 16), 25.0, 27.5))
        p.append(part(s.circle(a, o, 1.5, 16), 27.5, 29.5, 2.0, 'dome'))
    # The drum, the dome and its finial.
    da, do = 39.2, -5.0
    p.append(part(s.circle(da, do, 9.8), 25.0, 30.5))
    p.append(part(s.circle(da, do, 9.4), 30.5, 40.0, 9.5, 'dome'))
    p.append(part(s.circle(da, do, 1.0, 16), 40.0, 44.5, 4.5, 'cone'))
    # Its mark: the dome on the central block, the two corner towers and the long front.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '##.#####.##',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the garden, looking north-east at the front.
    return {'o': outline, 'p': p, 'v': 40, 'g': mark}
