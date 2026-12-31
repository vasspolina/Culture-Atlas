"""Intuit Art Museum, 756 North Milwaukee Avenue, Chicago: two joined three-storey brick shop buildings of the 19th century, each three windows
wide, with flat roofs behind low parapets; reopened in 2025 after a renovation by Doyle & Associates that took in all three floors.

Plan: OpenStreetMap (way 210308110). It is as wide as the two decorated fronts and stops at the plain red front of number 760.
Heights: the USGS laser scan of 2017 (IL_4County_Cook_2017), in metres above the pavement, moved 0.6 m to meet the map: north-western front
15.7, south-eastern front 15.4; roofs 15.0 and 14.8 at the front, falling to 13.6 in the middle and 13.9 at the back; long roof light
15.9; stair head at the back corner 16.9. The scan is older than the renovation. The fronts in photographs of 2025 have the same storeys and
cornices, and the roof light still shows in the aerial view, whose date is not known; anything added to the roof since is missing here.
Photographs of 2025 with the museum's sign: news.wttw.com, chicagogallerynews.com, wbez.org, happeningnext.com.
Left out: machines, small roof lights, patterns, cornices. Seen: the street front and part of the south-eastern side; the back only from above.

`along` runs south-east along Milwaukee Avenue (bearing 131.3), `out` runs south-west, away from the street; 0, 0 is 41.89536, -87.6546.
"""


def draw(h):
    b = 131.3
    s = h.site(b, 41.89536, -87.6546)
    part, box = h.part, s.box
    w, m, e, f, r, t = -8.45, -1.3, 5.85, -19.35, 17.3, .4      # west side, joint, east side, street, back, wall thickness

    def lean(a0, a1, o0, o1, low, high, turn=90):
        q = part(box(a0, a1, o0, o1), 0, high, round(high - low, 2), 'skillion')
        q[5] = round((b + turn) % 360, 1)
        return q

    p = [lean(w + t, m, f + t, 6.0, 13.6, 15.1), lean(m, e - t, f + t, 6.0, 13.6, 14.85),
         part(box(w + t, e - t, 6.0, r), 0, 13.8),
         part(box(w, m, f, f + t), 0, 15.7), part(box(m, e, f, f + t), 0, 15.4),
         lean(w, w + t, f + t, 6.0, 14.1, 15.6), part(box(w, w + t, 6.0, r), 0, 14.2),
         lean(e - t, e, f + t, 6.0, 14.4, 15.3), part(box(e - t, e, 6.0, r), 0, 14.4),
         lean(-3.1, .3, -13.4, 2.5, 14.6, 15.9, 0),
         part(box(w, -5.0, 13.2, r), 0, 16.9)]
    # The two fronts side by side, three windows each on two floors, over wide shop windows.
    mark = ['###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '#...###...#',
            '#...###...#']
    return {'o': [box(w, e, f, r)], 'p': p, 'v': 236, 'g': mark}
