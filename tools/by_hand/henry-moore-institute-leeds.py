"""Henry Moore Institute, 74 The Headrow, Leeds: three Victorian wool merchants' offices converted by Jeremy Dixon
and Edward Jones (1988-93, opened 22 April 1993), fronted on The Headrow by a blank wall of polished black granite
in a stone frame, raised on a plinth of steps, with a glazed bridge over Alexander Street to Leeds Art Gallery.

Sources: OpenStreetMap way 78507133 (name Henry Moore Institute, 74 The Headrow), a clean 22.9 by 26 m block with a
notch on its west side, kept as the outline; way 1337751136, the bridge (levels 1-2) to the gallery; Wikipedia
(architects, date, three merchants' offices, the bridge); Wikimedia Commons "Henry Moore Institute, Leeds (4th May
2010).jpg" (the granite front from the Headrow, looking north), "Henry Moore Centre, Leeds.jpg" (the corner from
Cookridge Street: the granite box, the brick range with its stone gable and chimney behind it) and "Between Leeds
Art Gallery and Henry Moore Institute" (the glazed link). No heights are published: the granite front 16 m from the
street, its plinth 1.2 m, the gabled east range's eaves 15.5 m and ridge 20.5 m, its chimney 23 m, the flat west
part 14 m and the bridge 4-8 m are estimates scaled from the front photograph (its width against the mapped 22.9 m,
the doorway at about 3 m). The granite box's depth (8 m) is judged from the corner photograph.

`along` runs east (86.25 deg) along the Headrow front, from the west side on Alexander Street (0) to the east side
on Cookridge Street (22.9); `out` runs south, from the back (-26) to the granite front (0). Frame origin: the
footprint's south-west corner.
"""


def draw(h):
    s = h.site(86.25, 53.7999532, -1.5476855)
    part = h.part
    p = []
    # The plinth of steps before the front, wider than it.
    p.append(part(s.box(-1.5, 24.5, 0.0, 4.5), 0, 1.2))
    # The polished black granite front: a blank box in a stone frame, wrapping the Cookridge Street corner.
    p.append(part(s.box(0.0, 22.9, -8.0, 0.0), 0, 16.0))
    # The west part behind it, flat-roofed, with the notch where the bridge lands.
    p.append(part(s.ring([(0.0, -26.0), (12.0, -26.0), (12.0, -8.0), (3.0, -8.0), (3.0, -18.2), (0.0, -18.2)]), 0, 14.0))
    # The east range of the merchants' offices: brick, ridge running back from the Headrow, its stone gable rising
    # over the granite front, with a chimney stack on the gable.
    p.append(part(s.box(12.0, 22.9, -26.0, -8.0), 0, 20.5, 5.0, 'gabled'))
    p.append(part(s.box(16.3, 18.6, -9.2, -7.8), 0, 23.0))
    # The glazed bridge over Alexander Street to Leeds Art Gallery.
    p.append(part(s.box(-7.2, 0.5, -22.6, -20.4), 4.0, 8.0))

    o = [s.at(a, b) for a, b in [
        (0.4, -26.0), (14.5, -26.0), (22.9, -26.0), (22.9, 0.0), (11.2, 0.0), (0.0, 0.0), (0.0, -8.2), (3.0, -8.2),
        (3.1, -18.2), (0.4, -18.2), (0.5, -20.9), (0.5, -22.1)]]
    mark = [
        '........#..',
        '.......###.',
        '......####.',
        '##########.',
        '#.#.#.#.##.',
        '##########.',
        '######.###.',
        '######.###.',
        '######.###.',
        '##########.',
        '###########',
    ]
    return {'o': [o + [o[0]]], 'p': p, 'v': 356, 'g': mark}
