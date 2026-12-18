"""British Museum, London (Robert Smirke, 1823 to 1852; Reading Room, Sydney Smirke, 1857; King Edward VII galleries,
John Burnet, 1914; Great Court roof, Foster and Partners, 2000; World Conservation and Exhibitions Centre, 2014).

OpenStreetMap maps the museum in detail (328 parts: the quadrangle, the 44 columns of the south front one by one, the
Great Court's glass roof in its panels, the Reading Room's dome and lantern), and the mapped parts are kept as they
are (tools/by_hand/mapped/british-museum-london.json). Their heights agree with the published ones: the columns stand
15 m (published 45 ft, 13.7 m, on a 2 m base), the Reading Room's dome is 40 m across and tops at 34 m (published
140 ft across and 106 ft high inside), the glass roof rises from 21.6 m at the court's walls to 26.9 m (published
26.3 m at its highest) over a court mapped about 100 by 75 m (published 96 by 72 m). Checked against photographs of
the south front and of the Great Court (Wikimedia Commons).

One thing is added. The pediment is mapped as a slice 2.6 m deep at the front of the portico, so it stood as a thin
triangle with flat roof behind it; the photographs show its roof running back over the whole portico to the main
block. That roof is drawn here over the portico's full depth, 12 m (estimated from the mapped column rows and wall),
at the mapped eave and ridge, 20 and 24 m.

`along` runs east-north-east with the south front (bearing 55); `out` runs south-south-east, towards the forecourt and
Great Russell Street. The portico's front is at out = 60.5 and the Reading Room's centre at along = -5, out = -23.
"""


def draw(h):
    s = h.site(55)
    m = h.mapped
    p = list(m['p'])
    # The portico's roof, from the pediment back to the wall of the main block; its ridge runs out, like the pediment's.
    p.append([[s.box(-24.4, 13.6, 48.4, 60.5)], 17.0, 24.0, 4.0, 'gabled', None, 1])
    # Its mark: the pediment on its columns.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the forecourt on Great Russell Street, looking north-north-west at the south front.
    return {'o': m['o'], 'p': p, 'v': 325, 'g': mark}
