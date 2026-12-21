"""Museum of Art & Photography (MAP), Kasturba Road, Bengaluru (Mathew & Ghosh Architects, opened 2023).

From Iwan Baan's photographs on Dezeen (2023: the view across Kasturba Road from the Government Museum's portico, the
corner with its Y-shaped column, an aerial view along the road) and the architects' drawings on ArchDaily (ground and
terrace floor plans, sections AA and BB, with levels). A steel box clad in embossed stainless steel holds four floors of
galleries; it cantilevers over a narrower glazed ground floor and a recessed first floor, and carries a roof terrace
(cafe, members' lounge, kitchen and washrooms) under a light canopy. The box's road end is cut on a slant.
Published levels (section, metres): ground floor 101.175, first 104.135, second 107.17, terrace 116.125; heights here are
from the ground floor. Measured from the drawings' scale bars (estimates to about half a metre): the box 12.6 m wide and
40 to 45 m long, its underside at 6.1 m, parapet 16.5 m; the glazed ground floor 8.8 m wide; canopy at about 19.5 to
20.3 m, the raised middle of it to about 21 m. The footprint is OpenStreetMap's (way 1124083558), which matches the
box in the plans; the stair at the back is from the plans. `along` runs from the box's rear south-west corner
north-north-west towards Kasturba Road; `out` runs square to it, to the north-east.
"""


def draw(h):
    s = h.site(334.8, 12.9743197, 77.596886)
    part = h.part
    W = 12.6
    # The box as mapped: rear SW corner, rear NE, front NE, the slanted road end, the SW side's kink.
    mapped = [[77.596886, 12.9743197], [77.5969923, 12.9743656], [77.5968139, 12.9747343], [77.5967123, 12.9746417],
              [77.596744, 12.9745829]]
    box = mapped + [mapped[0]]
    p = []
    # The glazed ground floor, narrower than the box; the entrance lobby under the cantilever at the road end.
    p.append(part(s.box(2.2, 38.0, 1.9, 10.7), 0, 3.3))
    # The first floor (auditorium), recessed slightly behind the box's faces.
    p.append(part(s.box(0.6, 39.0, 0.5, W - 0.5), 3.3, 6.1))
    # The stainless steel box: second to fourth floors and the terrace parapet.
    p.append(part(box, 6.1, 16.5))
    # On the terrace: the members' lounge at the road end and the kitchen, lift and washroom block down the middle.
    p.append(part(s.box(29.7, 38.4, 2.1, 10.9), 16.5, 19.4))
    p.append(part(s.box(1.8, 26.0, 5.7, 10.9), 16.5, 19.4))
    # The canopy over the terrace, with its raised middle.
    p.append(part(s.ring([(0.8, -1.2), (0.6, W - 0.3), (44.2, W - 0.3), (40.0, -1.2)]), 19.4, 20.3))
    p.append(part(s.box(14.0, 26.0, 2.5, 10.1), 20.3, 21.0))
    # The stair at the back, outside the box.
    p.append(part(s.box(-4.8, 0, 4.8, 12.2), 0, 17.0))
    mark = ['...........',
            '.#########.',
            '.#.......#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.##.#.#.###',
            '.#.#.#.#.#.',
            '.##.#.#.###',
            '.#########.',
            '...#####...',
            '...#####...']
    # Seen as in the photograph from the Government Museum across Kasturba Road: the camera looks east at the road end
    # and the long south-west side.
    return {'o': [box], 'p': p, 'v': 95, 'g': mark}
