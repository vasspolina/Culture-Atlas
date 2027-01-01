"""Alderney Society Museum, High Street, St Anne, Alderney: the island's old school of 1790, a long rendered hall of
one tall storey with round-headed windows under a slate roof, and a second, shorter range under its own roof along
the east side. It stands behind the houses of the High Street, reached through the gateway beside the old church's
clock tower.

Sources: OpenStreetMap's outline (way 604407015); Esri's aerial view, for the two parallel roofs; the photograph on
tracesofwar.com's page for the Alderney Museum, which shows the west side from the lane, and Alamy's captioned
photographs of the museum's gateway by the clock tower.
Measured: the plan (OpenStreetMap). No height is published.
Estimated from the photograph, taking the arched door as 2.8 m: eaves 5 m; ridges 7.8 m and 6.8 m from the widths
of the two ranges. The east side appears in no photograph seen and is drawn from the aerial view.
`along` runs north and `out` east.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    west = [(0.6, -9.5), (21.2, -13.4), (22.7, -5.4), (2.1, -1.5)]
    east = [(9.7, -2.9), (22.7, -5.4), (23.7, -0.2), (10.7, 2.2)]
    p = [part(s.ring(west), 0, 7.8, 2.8, 'gabled'),
         part(s.ring(east), 0, 6.8, 1.8, 'gabled')]
    o = [(0.6, -9.5), (21.2, -13.4), (23.7, -0.2), (10.7, 2.2), (9.7, -2.9), (2.1, -1.5)]
    mark = ['...........',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 79, 'g': mark}
