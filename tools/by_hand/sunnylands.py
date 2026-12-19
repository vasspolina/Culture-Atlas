"""Sunnylands, the Annenberg house, Rancho Mirage (A. Quincy Jones with Frederick E. Emmons, 1963-66).

The record stands for the estate; its building is the historic house, which OpenStreetMap names "Annenberg Residence"
(way 470079610) about 160 m east of the pin, on the golf course. The visitor centre (Frederick Fisher, 2012) is a
separate building 400 m to the northeast and is not drawn here.

Sources: Esri World Imagery at zoom 19 laid over OpenStreetMap's outline (they agree), the photograph from the pool
lawn on Wikimedia Commons ("Sunnylands historic house.jpg"), and the house's Wikipedia article (25,000 sq ft, one
storey, known for its pink roof). Published: the plan, from the mapped outline. Measured on the aerial: the pyramid,
31 by 30 m, over the atrium at the house's southeast; its square skylight lantern at the apex; the L-shaped white
pergola round the terrace west and south of it (left out of the mapped outline). Estimated, no heights are published:
the flat roofs at 4.2 m, the pyramid's eaves at 4.4 m and apex at 10.6 m (a pitch of about 22 degrees, read off the
photograph), the lantern to 12.6 m, the pergola at 3.2 to 3.6 m on posts. The chimney in the photograph is left out:
the aerial does not show clearly where it stands.

`along` runs east along the house's grid, which is turned 4.4 degrees clockwise from the compass; `out` runs south.
The origin is the centre of the mapped outline.
"""

# OpenStreetMap: the house (way 470079610) and the two service blocks across the entrance court (470079611, 470079613).
HOUSE = [[-116.4109016, 33.7769009], [-116.4108767, 33.7771723], [-116.4109406, 33.7771764], [-116.4109385, 33.7771993],
         [-116.4110129, 33.777204], [-116.4110103, 33.7772321], [-116.4111327, 33.7772399], [-116.4111412, 33.7771466],
         [-116.411446, 33.7771659], [-116.4114434, 33.777222], [-116.4116803, 33.7772371], [-116.4116658, 33.7773944],
         [-116.4115032, 33.7773841], [-116.4115055, 33.7773588], [-116.4114632, 33.7773562], [-116.4114654, 33.7773307],
         [-116.4114272, 33.7773284], [-116.4114172, 33.7774439], [-116.4113386, 33.7774392], [-116.4113468, 33.7773326],
         [-116.411295, 33.7773298], [-116.4112929, 33.7773567], [-116.4112543, 33.7773547], [-116.4112567, 33.7773243],
         [-116.4111622, 33.7773193], [-116.4111591, 33.7773596], [-116.4110529, 33.7773534], [-116.4110543, 33.7773366],
         [-116.4109462, 33.7773303], [-116.4109503, 33.7772824], [-116.410856, 33.7772768], [-116.4108522, 33.7773213],
         [-116.4107964, 33.777318], [-116.4107874, 33.7774215], [-116.4106185, 33.7774113], [-116.4106295, 33.777286],
         [-116.4107269, 33.777292], [-116.4107305, 33.7772521], [-116.4106306, 33.7772459], [-116.410634, 33.7772085],
         [-116.4104678, 33.7771979], [-116.4104804, 33.777061], [-116.4103243, 33.777051], [-116.4103305, 33.7769852],
         [-116.4103856, 33.7769889], [-116.4104003, 33.7768387], [-116.4104939, 33.776845], [-116.4105001, 33.7767819],
         [-116.4105019, 33.7767497], [-116.4105845, 33.7767551], [-116.4105832, 33.7767691], [-116.4105811, 33.7767908],
         [-116.4106699, 33.7767956], [-116.4106616, 33.7768857], [-116.4109016, 33.7769009]]
NORTH_W = [[-116.4111457, 33.777543], [-116.41115, 33.7774781], [-116.4109084, 33.7774642], [-116.4109045, 33.7775109],
           [-116.410927, 33.7775122], [-116.4109252, 33.7775337], [-116.4111457, 33.777543]]
NORTH_E = [[-116.4108408, 33.7775126], [-116.4108448, 33.7774613], [-116.4107698, 33.7774572], [-116.4107659, 33.7775086],
           [-116.4108408, 33.7775126]]


def draw(h):
    s = h.site(94.4, 33.777183, -116.410949)
    part = h.part
    p = []
    # The one-storey wings, flat-roofed, over the whole mapped plan; and the two blocks north of the entrance court.
    p.append(part([[round(x, 6) for x in c] for c in HOUSE], 0, 4.2))
    p.append(part([[round(x, 6) for x in c] for c in NORTH_W], 0, 3.8))
    p.append(part([[round(x, 6) for x in c] for c in NORTH_E], 0, 3.8))
    # The pink pyramid over the atrium, 31 by 30 m, and the square lantern at its apex.
    p.append(part(s.box(6.8, 37.8, 0.6, 30.9), 0, 10.6, 6.2, 'pyramidal'))
    p.append(part(s.box(20.9, 24.5, 14.0, 17.6), 9.8, 12.6))
    # The white pergola round the terrace, west and south of the pyramid, a flat lattice on slender posts.
    p.append(part(s.box(-4.5, 2.5, 7.5, 42.0), 3.2, 3.6))
    p.append(part(s.box(2.5, 29.0, 32.5, 42.0), 3.2, 3.6))
    for a, o in ((-4.2, 8.0), (-4.2, 16.5), (-4.2, 25.0), (-4.2, 33.5), (-4.2, 41.7),
                 (4.5, 41.7), (13.0, 41.7), (21.5, 41.7), (28.6, 41.7)):
        p.append(part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, 3.2))
    # The ground it covers: the mapped house, the service blocks and the pergola's terrace.
    o = [[[round(x, 6) for x in c] for c in HOUSE], [[round(x, 6) for x in c] for c in NORTH_W],
         [[round(x, 6) for x in c] for c in NORTH_E],
         s.ring([(-4.5, 7.5), (6.6, 7.5), (6.6, 31.2), (29.0, 31.2), (29.0, 42.0), (-4.5, 42.0)])]
    # Its mark: the pyramid with its lantern over the long low house and the pergola's posts.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the pool lawn to the west-northwest, as in the photograph: the camera looks east-southeast.
    return {'o': o, 'p': p, 'v': 115, 'g': mark}
