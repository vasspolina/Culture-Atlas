"""National Museum of Bhutan, Paro: Ta Dzong, the round watchtower above Rinpung Dzong (built 1649, by the museum's site).

A tall half drum on the uphill side, a lower half drum of slightly smaller radius on the valley side, and a small round
tower with a gilt lantern at the centre. Seen in photographs from the uphill garden, from the court to the south and
from the valley. The place is OpenStreetMap's (way 187025042), whose outline is about a tenth too wide; the diameter of
the eaves (34 m) is measured on Esri World Imagery, the walls (31 m) from the overhang in the photographs.
Heights are scaled from the photographs, from the level of the south court: high eaves 16.5 m, low eaves 11.3, central
tower 22.4, near the 22 m the Skyscraper Center lists. They are good to about 2 m. The hill rises some 5 m behind
the tower, so the bridge to its upper door is shown on a taller pier than it has. Estimated: where the high half ends,
the direction it faces (east-north-east, from the bridge), the size of the entrance porch.

`along` runs uphill (bearing 65), `out` runs to its right, towards the south court, both from the tower's centre.
"""


def draw(h):
    s = h.site(65, 27.428731 + 5.05 / 111320, 89.425485 + 1.75 / 98820)
    part, p = h.part, []

    def fan(r, a, z0, z1, n=30):
        p.append(part(s.arc(0, 0, .5, r, -a, a, n), z0, z1))

    # The low half, towards the valley, under a shallow roof.
    p.append(part(s.circle(0, 0, 14.3, 48), 0, 11.3))
    for r, z in ((16.2, 11.3), (12.6, 11.7), (9.4, 12.1)):
        p.append(part(s.arc(0, 0, .5, r, 112, 248, 24), z, z + .4))
    # The tall half: wider behind, and returning a little way round on the smaller radius.
    fan(15.6, 90, 0, 16.5)
    fan(14.3, 113, 0, 16.5)
    for r, r1, z in ((17.3, 16.2, 16.5), (13.6, 12.8, 16.9), (10.2, 9.6, 17.3), (7.2, 7, 17.7)):
        fan(r, 90, z, z + .4)
        fan(r1, 116, z, z + .4)
    # The central tower, its eaves and the gilt lantern.
    p.append(part(s.circle(0, 0, 5, 32), 11.3, 21.3))
    p.append(part(s.circle(0, 0, 6.3, 32), 21.3, 21.6))
    p.append(part(s.circle(0, 0, 6.1, 32), 21.6, 22.4, .8, 'cone'))
    p.append(part(s.box(-1, 1, -1, 1), 22, 23.4))
    p.append(part(s.box(-1.9, 1.9, -1.9, 1.9), 23.4, 24.2, .7, 'pyramidal'))
    p.append(part(s.circle(0, 0, .3, 8), 24, 25.6, 1, 'cone'))
    # The bridge from the hillside to the upper door.
    p.append(part(s.box(15.4, 23.5, -1.1, 1.1), 10.1, 10.6))
    p.append(part(s.box(23.5, 27, -4, 2.2), 0, 10.6))
    # The entrance porch at the foot, on the valley side.
    p.append(part(s.ring([(-12.4, .5), (-19.6, 1.8), (-17.4, 14), (-9.6, 12.6)]), 3.4, 5.6, 1.9, 'hipped'))
    for a, o in ((-18.7, 2.6), (-17.9, 7.6), (-16.9, 12.8), (-12.6, 12.2)):
        p.append(part(s.box(a - .4, a + .4, o - .4, o + .4), 0, 3.4))

    outline = [s.circle(0, 0, 15.6, 48)]
    # The lantern, the small tower and the great drum with its dark band under wide eaves.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '...#####...',
            '###########',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.##.###.##.',
            '.#########.']
    return {'o': outline, 'p': p, 'v': 10, 'g': mark}
