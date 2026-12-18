"""Musée de la Kasbah, Espace d'art contemporain, Tangier: the former Kasbah prison on the Mechouar (built from the
17th century, under Moulay Ismail, about 1730 by Le360's account; a civil prison until the early 1970s; restored for
13 million dirhams and opened by the Fondation Nationale des Musées in December 2021). Architect not recorded.

Which building: OpenStreetMap's node "Espace d'art contemporain" (operator Fondation Nationale des Musées) sits in the
eastern lobe of the Dar el Makhzen multipolygon, the block on the west side of the Mechouar between the lane to the
Kasbah Museum's door (south) and the trees below the north rampart; Wikipedia's Kasbah Palace article puts the former
prison facing the Mechouar, and the former treasury (Commons, "Morocco Tangier Tribunal.jpg", camera on the Mechouar)
is the block south of the lane. The record's pin (35.789, -5.813) lies about 80 m north-west, among the houses on Rue
Riad Sultan; the model stands where the building does.

Sources: Esri World Imagery at zoom 19 (the plan: a flat-roofed block about 19 by 33 m, painted terraces, a light court
on its north side, a lower square bay at the south-east corner with a tree-shaded terrace in front of it); the entrance
photograph on fnh.ma (a tall plain white block, arched door near its south-east corner, small windows in three rows
along the face to the Mechouar, the stone rampart at the far end); Commons "Kasbah Tanger.Morocco - panoramio.jpg" (the
lane to the museum door, the prison's crenellated south wall on its right, as tall as the three-storey house opposite).
No published dimensions: the plan is measured off the imagery, which here lies about 3 m east of OpenStreetMap's
outline (the treasury's and the prison's east walls both), so it is moved 3 m west; the heights (11 to 11.5 m, three
storeys) are estimated from the photographs.

`along` runs north, up the Mechouar toward the rampart; `out` runs east, toward the square. Origin: the museum node.
"""


def draw(h):
    s = h.site(0, 35.788483, -5.8123164)
    part = h.part
    dx = -3.0   # imagery to OpenStreetMap

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0 + dx, e1 + dx)

    p = []
    # The south wing along the lane to the Kasbah Museum's door: its crenellated wall is the lane's north side.
    p.append(part(box(-5.5, 4.5, -12.3, 2.0), 0, 11.0))
    # The south-east bay with the entrance in its south face, and the raised terrace with steps in front of it.
    p.append(part(box(4.5, 9.5, -8.5, 2.0), 0, 11.0))
    p.append(part(box(4.5, 9.5, -12.3, -8.5), 0, 0.6))
    # The middle range, its east face on the Mechouar.
    p.append(part(box(-5.5, 11.5, 2.0, 9.5), 0, 11.5))
    # The light court and the two narrow ranges either side of it.
    p.append(part(box(-3.5, 10.0, 9.5, 13.5), 0, 1.0))
    p.append(part(box(10.0, 13.5, 9.5, 13.5), 0, 11.5))
    p.append(part(box(-5.5, -3.5, 9.5, 13.5), 0, 11.5))
    # The north range, toward the trees below the rampart.
    p.append(part(box(-4.5, 13.5, 13.5, 20.6), 0, 11.5))
    # The parapets along the two faces the photographs show: south (on the lane) and east (on the Mechouar).
    p.append(part(box(-5.5, 4.5, -12.3, -11.8), 11.0, 11.8))
    p.append(part(box(4.5, 9.5, -8.5, -8.0), 11.0, 11.8))
    p.append(part(box(9.0, 9.5, -8.5, 2.0), 11.0, 11.8))
    p.append(part(box(11.0, 11.5, 2.0, 9.5), 11.5, 12.3))
    p.append(part(box(13.0, 13.5, 9.5, 20.6), 11.5, 12.3))
    outline = [(-5.5, -12.3), (9.5, -12.3), (9.5, 2.0), (11.5, 2.0), (11.5, 9.5), (13.5, 9.5), (13.5, 20.6),
               (-4.5, 20.6), (-4.5, 13.5), (-5.5, 13.5)]
    o = s.ring([(n, e + dx) for e, n in outline])
    # Its mark: the tall white block with its crenellated top, small barred windows and the arched door.
    mark = ['#.#.#.#.#.#',
            '###########',
            '##.###.##.#',
            '##.###.##.#',
            '###########',
            '##.###.##.#',
            '###########',
            '#######.###',
            '######...##',
            '######...##',
            '######...##']
    # Seen from the Mechouar's south-east, as in the entrance photograph: the camera looks north-west.
    return {'o': [o], 'p': p, 'v': 315, 'g': mark}
