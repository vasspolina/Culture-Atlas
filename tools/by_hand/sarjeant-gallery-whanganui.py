"""Te Whare o Rehua Sarjeant Gallery, 4 Pukenamu Drive, Whanganui (Edmund Anscombe's office, design attributed to Donald
Hosie, 1917-1919; north wing Te Pataka o Ta Te Atawhai Archie John Taiaroa, Warren and Mahoney with Te Kahui Toi o
Tupoho, opened November 2024).

Sources: the outline OpenStreetMap maps (way 87977398, named, heritage list 167), which takes in both buildings: the
cruciform 1919 gallery to the southwest and the square 2024 wing to the northeast, joined by the rear arm. Photographs
on Wikimedia Commons: the front from the forecourt ("Sarjeant Gallery, Whanganui.jpg"), the front from the foot of the
Veterans' Steps ("NZL-wanganui-sarjeant-gallery.jpg") and the new wing from the lawn ("Te Pataka O Ta Te Atawhai Archie
John Taiaroa TA 2025-05-10 01.jpg" and "04"). Wikipedia: neo-classical, cruciform, galleries round a central space under
a hemispherical dome with an oculus; the famous facade faces south(west), the extension north. No heights are
published: the parapets (9 to 10.5 m), the dome (stepped base about 15 m across, dome about 9.5 m across, top about 17 m)
and the wing (glazed ground storey under a dark box to about 11.5 m, plant screen to about 13.5 m) are estimated from
the photographs, scaled by the mapped widths.

`along` runs at bearing 38, from the front of the old gallery (along = -52.5, facing the steps) back to the new wing
(along -3.5 to 36); `out` runs square to it, toward the southeast.
"""


def draw(h):
    s = h.site(37.8, -39.931028, 175.053608)
    part = h.part
    p = []
    # The 1919 gallery: a long body with wings at either end, a projecting front pavilion and a shorter rear arm.
    p.append(part(s.box(-40.7, -17.0, -29.4, 21.7), 0, 9.5))          # the long body and its two end wings
    p.append(part(s.box(-52.5, -40.7, -17.5, 10.5), 0, 10.5))         # the front pavilion with its columns in antis
    p.append(part(s.box(-51.0, -42.0, -13.0, 6.0), 10.5, 11.3))       # the low attic over the entrance
    p.append(part(s.box(-17.0, -3.5, -17.0, 9.6), 0, 9.0))            # the rear arm, now the link to the new wing
    # The dome over the central hall: a stepped base, a short drum, the hemisphere and the ring round its oculus.
    da, do = -29.0, -4.0
    p.append(part(s.circle(da, do, 7.5, 32), 9.5, 10.6))
    p.append(part(s.circle(da, do, 6.6, 32), 10.6, 11.6))
    p.append(part(s.circle(da, do, 5.4, 32), 11.6, 12.4))
    p.append(part(s.circle(da, do, 4.8, 32), 12.4, 16.6, 4.2, 'dome'))
    p.append(part(s.circle(da, do, 1.4, 16), 16.0, 17.0))
    # The 2024 wing: a glazed ground storey under a dark square box, a plant screen set back on its roof.
    p.append(part(s.ring([(-3.5, -23.5), (36.3, -23.5), (36.2, 15.2), (21.5, 15.3), (21.5, 16.8), (-3.5, 16.8)]), 0, 11.5))
    p.append(part(s.box(4.0, 30.0, -16.0, 10.0), 11.5, 13.5))
    # The ground both cover, as OpenStreetMap outlines it.
    pts = [(-3.3, -23.5), (36.3, -23.5), (36.2, 15.2), (21.5, 15.3), (21.5, 16.8), (-3.5, 16.8), (-3.6, 9.6), (-17.0, 9.6),
           (-17.0, 21.7), (-40.6, 21.7), (-40.7, 10.5), (-52.5, 10.6), (-52.6, -17.5), (-40.8, -17.6), (-40.8, -29.4),
           (-18.0, -29.4), (-17.9, -16.9), (-8.3, -16.9), (-4.0, -16.5)]
    # The mark: the dome over the long front with its columned centre.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Veterans' Steps: the front faces southwest, so the camera looks northeast.
    return {'o': [s.ring(pts)], 'p': p, 'v': 38, 'g': mark}
