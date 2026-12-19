"""Museo de America, Avenida de los Reyes Catolicos 6, Ciudad Universitaria, Madrid (Luis Moya Blanco and Luis
Martinez-Feduchi, designed 1943, built 1943-1954, opened 1965; completed by Anton Capitel, reopened 1994).

A brick convent-like block round a planted cloister, with a church-like nave on its south-east side, a pedimented stone
entrance pavilion facing the stair plaza to the south-west, and a tall neo-baroque tower at the far end of the west wing.
Sources: OpenStreetMap's mapping (relation 1621002 and its building parts, from the Catastro), which has the plan, the
cloister and the wings' heights right but stands the tower at 35 m and the entrance as three plain blocks; Esri
satellite imagery (the tower's shadow, the pavilion's pinnacles); Wikimedia Commons photographs: "Museo de America de
Madrid - 01.jpg" (tower and entrance from the plaza), "El Museo de America desde el Faro de Moncloa" (the pavilion and the
nave from above), "Museo de America (Madrid) 01.jpg" (the pavilion head-on), and the tower beside the Moncloa arch.
No height is published for the tower; its stages are estimated from the photographs, scaled by the shaft's mapped
width (12.2 m) and the wings' mapped eaves: shaft cornice about 32 m, belfry to 45 m, cross about 60 m. The pavilion
(eaves level with the nave's, pediment to about 23 m) and the low terrace with three doors in front of it are estimated
from the same photographs. Everything else is OpenStreetMap's parts as mapped.
`along` runs south-east along the entrance front (bearing 122.5); `out` runs south-west, out toward the plaza; the
pavilion's face is at out = 46.5, the tower's middle at along -26.4, out 67.3.
"""

# The mapped outline and parts (OpenStreetMap, as held in assets/buildings before this file).
OUTLINE_0 = [[-3.721816, 40.437902], [-3.722077, 40.438038], [-3.722179, 40.437922], [-3.722174, 40.43792], [-3.722253, 40.43783], [-3.722371, 40.437891], [-3.722317, 40.437953], [-3.722628, 40.438111], [-3.722501, 40.438255], [-3.722511, 40.43826], [-3.722056, 40.438777], [-3.721298, 40.438391], [-3.721756, 40.437871], [-3.721816, 40.437902]]
OUTLINE_1 = [[-3.721993, 40.438538], [-3.722197, 40.438306], [-3.721894, 40.438152], [-3.721693, 40.438383], [-3.721993, 40.438538]]
OUTLINE_2 = [[-3.722379, 40.438192], [-3.722189, 40.438095], [-3.722237, 40.43804], [-3.722427, 40.438138], [-3.722379, 40.438192]]
# [ring, base, top, roof, shape, roof direction, across], as mapped.
MAPPED = [
    ([[-3.721878, 40.43808], [-3.721942, 40.438007], [-3.721731, 40.437899], [-3.721407, 40.438268], [-3.721615, 40.438374], [-3.721878, 40.43808]], 0, 12.8, 3.2, "gabled", None, 0),  # the nave's aisles
    ([[-3.721878, 40.43808], [-3.722295, 40.438292], [-3.722013, 40.438611], [-3.72156, 40.438378], [-3.72147, 40.438479], [-3.722056, 40.438777], [-3.722511, 40.43826], [-3.721965, 40.437981], [-3.721878, 40.43808]], 0, 16.0, 3.2, "gabled", None, 0),  # the wings round the cloister
    ([[-3.721878, 40.43808], [-3.721894, 40.438152], [-3.722197, 40.438306], [-3.722295, 40.438292], [-3.721878, 40.43808]], 0, 8.2, 1.8, "skillion", 34, 0),  # a cloister walk
    ([[-3.721575, 40.438353], [-3.721449, 40.438289], [-3.721761, 40.437934], [-3.721887, 40.437998], [-3.721575, 40.438353]], 0, 19.2, 3.2, "gabled", None, 0),  # the nave
    ([[-3.721457, 40.438428], [-3.721365, 40.438381], [-3.721428, 40.43831], [-3.72152, 40.438357], [-3.721457, 40.438428]], 0, 16.0, 3.2, "hipped", None, 0),  # the hipped east corner
    ([[-3.721993, 40.438538], [-3.722013, 40.438611], [-3.721595, 40.438397], [-3.721693, 40.438383], [-3.721993, 40.438538]], 0, 8.2, 1.8, "skillion", 214, 0),  # a cloister walk
    ([[-3.721579, 40.438355], [-3.72156, 40.438378], [-3.721595, 40.438397], [-3.721615, 40.438374], [-3.721579, 40.438355]], 0, 7.9, 1.5, "skillion", 304, 0),  # a lean-to at the cloister corner
    ([[-3.722295, 40.438292], [-3.722197, 40.438306], [-3.721993, 40.438538], [-3.722013, 40.438611], [-3.722295, 40.438292]], 0, 8.2, 1.8, "skillion", 124, 0),  # a cloister walk
    ([[-3.721693, 40.438383], [-3.721894, 40.438152], [-3.721878, 40.43808], [-3.721595, 40.438397], [-3.721693, 40.438383]], 0, 8.2, 1.8, "skillion", 304, 0),  # a cloister walk
    ([[-3.72147, 40.438479], [-3.721298, 40.438391], [-3.721407, 40.438268], [-3.721579, 40.438355], [-3.72147, 40.438479]], 0, 9.6, 0, "", None, 0),  # the low east block
    ([[-3.722317, 40.437953], [-3.722628, 40.438111], [-3.722501, 40.438255], [-3.722379, 40.438192], [-3.722427, 40.438138], [-3.722237, 40.43804], [-3.722317, 40.437953]], 0, 12.8, 3.2, "gabled", None, 0),  # the west wing
    ([[-3.722237, 40.43804], [-3.722145, 40.438144], [-3.722033, 40.438087], [-3.722203, 40.437895], [-3.722317, 40.437953], [-3.722237, 40.43804]], 0, 16.0, 3.2, "gabled", None, 0),  # the west wing's arm to the tower
]


def draw(h):
    s = h.site(122.5)
    part = h.part
    # Keep OpenStreetMap's wings, nave, aisles and cloister walks; its tower (35 m) and the three blocks it mapped for
    # the entrance are drawn again below.
    p = [[[ring], base, top, roof, shape, d, across] for ring, base, top, roof, shape, d, across in MAPPED]

    # The entrance pavilion: a stone block as wide as the nave and its aisles, its eaves level with the nave's.
    p.append(part(s.box(-8, 12, 34, 46.5), 0, 16.0))
    # Above it the attic and the pediment, its gable to the plaza (deeper than wide, so the ridge runs out).
    p.append(part(s.box(-4, 8, 33, 46.5), 16.0, 23.0, 3.5, 'gabled'))
    # Pinnacles on the pediment's corners and the pavilion's shoulders.
    for a, o, z in ((-4, 46, 23.0 - 3.5), (8, 46, 23.0 - 3.5), (-7.5, 46, 16.0), (11.5, 46, 16.0)):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), z, z + 2.4, 2.4, 'pyramidal'))
    # The rusticated terrace with three doors in front of it, reached by stairs at each side.
    p.append(part(s.box(-9, 12.5, 46.5, 51), 0, 5.0))

    # The tower, on a 12.2 m square: a plain shaft with corner pilasters to its cornice.
    ta, to = -26.4, 67.3
    p.append(part(s.box(ta - 6.1, ta + 6.1, to - 6.1, to + 6.1), 0, 31.2))
    p.append(part(s.box(ta - 6.7, ta + 6.7, to - 6.7, to + 6.7), 31.2, 32.4))
    # The belfry: narrower, with a pinnacle on each corner of the cornice below it.
    p.append(part(s.box(ta - 4.8, ta + 4.8, to - 4.8, to + 4.8), 32.4, 44.4))
    p.append(part(s.box(ta - 5.4, ta + 5.4, to - 5.4, to + 5.4), 44.4, 45.4))
    for da in (-5.6, 5.6):
        for do in (-5.6, 5.6):
            p.append(part(s.box(ta + da - 0.6, ta + da + 0.6, to + do - 0.6, to + do + 0.6), 32.4, 36.4, 4.0, 'pyramidal'))
            p.append(part(s.box(ta + da * 0.85 - 0.5, ta + da * 0.85 + 0.5, to + do * 0.85 - 0.5, to + do * 0.85 + 0.5),
                          45.4, 48.6, 3.2, 'pyramidal'))
    # The upper stage, the small dome, the lantern and the cross.
    p.append(part(s.circle(ta, to, 3.6, 16), 45.4, 50.0))
    p.append(part(s.circle(ta, to, 3.4, 16), 50.0, 53.4, 3.0, 'dome'))
    p.append(part(s.circle(ta, to, 1.3, 12), 53.4, 57.2, 1.0, 'dome'))
    p.append(part(s.circle(ta, to, 0.4, 8), 57.2, 60.0, 2.8, 'cone'))

    # The ground: OpenStreetMap's outline (with the cloister and the west light well as holes), and the terrace.
    outer = OUTLINE_0[1:-1] + [s.at(12.5, 51), s.at(-9, 51), s.at(-9, 46.4)]
    o = [outer + [outer[0]], OUTLINE_1, OUTLINE_2]

    # Its mark: the tower to the left, the pedimented pavilion to the right.
    mark = ['..#........',
            '..#........',
            '.###.......',
            '.###.......',
            '#####...#..',
            '.###...###.',
            '.###..#####',
            '.###.######',
            '.###.##.###',
            '.#########.',
            '###########']
    # Seen from the plaza, as in the photographs: the camera looks north-north-east at the pavilion with the tower on the left.
    return {'o': o, 'p': p, 'v': 20, 'g': mark}
