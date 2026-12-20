"""Huis Sonneveld (Sonneveld House), Jongkindstraat 12, Rotterdam (Brinkman & Van der Vlugt, Leendert van der Vlugt, 1932-33).

A white three-storey villa on a steel frame: a plain box about 16 by 10 m whose two upper floors overhang a recessed,
tiled ground floor, with ribbon windows to the west, two storeys of loggias to the east (garden) side, cantilevered
balconies at the south end, a low one-storey service wing to the north-east, and a stair house with a rounded end and a
chimney on the roof terrace. Sources: OpenStreetMap's footprint (way 255337548, untagged but under the museum's node
34051015) for the plan, which matches the photographs; Wikimedia Commons photographs: RCE "West en zuidgevel" and
"noord en west-gevel" (20192157/8), RCE north facade with main entrance, east facade (20319078) and roof stair house
(20319082), "Rotterdam Sonneveld House seen from the west", "Rotterdam - Huis Sonneveld" and the museum's model.
No published heights were found: the parapet at 10.4 m, ground floor 2.9 m, stair house 12.9 m and chimney 13.8 m are
estimated from the west-facade photographs against the 16 m length of the footprint; the service wing (3.4 m), the
ground-floor recesses and the balconies are estimated from the photographs. The loggias on the garden side lie inside
the box and are not cut out. Het Nieuwe Instituut across the street is drawn in its own file and is not touched here.
`along` runs north-north-west (bearing 339) along the long west facade from its south-west corner; `out` runs east-north-
east, into the garden; the box spans along 0 to 15.9, out 0 to 9.9.
"""


def draw(h):
    s = h.site(339, 51.9155213, 4.4723313)
    part = h.part
    p = []
    # The ground floor, set back under the upper floors on the west and cut away at the north-west corner for the entrance.
    p.append(part(s.ring([(0.3, 1.2), (13.6, 1.2), (13.6, 4.6), (15.9, 4.6), (15.9, 9.9), (0.3, 9.9)]), 0, 2.9))
    # The upper two floors, the white box with its flat roof terrace; the stair bay steps 2 m out at the north end.
    p.append(part(s.box(0, 15.9, 0, 9.9), 2.9, 10.4))
    p.append(part(s.box(15.9, 17.9, 4.6, 9.9), 0, 10.4))
    # The one-storey service wing to the north-east.
    p.append(part(s.box(11.6, 17.9, 9.9, 16.3), 0, 3.4))
    # The balconies cantilevered from the south end, two levels.
    for z in (2.9, 6.2):
        p.append(part(s.box(-1.6, 0, 5.4, 9.9), z, z + 1.1))
    # On the roof: the stair house with its rounded north end, and the chimney.
    p.append(part(s.box(8.7, 12.4, 3.5, 7.5), 10.4, 12.9))
    p.append(part(s.circle(12.4, 5.5, 2.0, 24), 10.4, 12.9))
    p.append(part(s.box(9.6, 10.4, 5.1, 5.9), 12.9, 13.8))
    # The ground the house covers, as OpenStreetMap outlines it.
    o = s.ring([(0, 0), (13.8, 0), (15.9, 0), (15.9, 4.6), (16.0, 9.5), (17.9, 9.6), (17.9, 16.3), (11.6, 16.2),
                (11.6, 9.9), (0, 9.9), (0.1, 2.7)])
    # Its mark: the west facade, the box on its recessed ground floor, the ribbon window, the stair house on the roof.
    mark = ['....###....',
            '....####...',
            '###########',
            '#.##.##.###',
            '#.........#',
            '#.........#',
            '###########',
            '#.........#',
            '###########',
            '.#########.',
            '.#########.']
    # Seen from the south-west, as in most photographs: the camera looks north-east at the west facade and south balconies.
    return {'o': [o], 'p': p, 'v': 50, 'g': mark}
