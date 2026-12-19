"""Bin Jelmood House, Msheireb Museums, Doha.

The record is the Msheireb Museums: four restored courtyard houses (Bin Jelmood, Company House, Mohammed Bin Jassim,
Radwani) in the Heritage Quarter of Msheireb Downtown, restored and turned into museums by John McAslan + Partners
(opened 2015; works 2011 to 2018). The houses stand apart, divided by lanes, so one is drawn: Bin Jelmood House, the
house the record names among its other names and the largest of the four. It was rebuilt almost from nothing on its
excavated plan; an exhibition hall lies under its courtyard.

The record's pin (25.28282, 51.52558) sits on Msheireb Metro station, about 570 m south-west of the house; the house is
drawn where it stands, around 25.28712, 51.52866 (OpenStreetMap way 524170024, "Bin Jelmood House").

Sources: the OpenStreetMap outline (a four-cornered block, 48 by 70 to 80 m, 8 m high, 2 levels), the McAslan site plan
of the four houses, Esri aerial imagery, and courtyard photographs published by McAslan and AEB (the restoring
contractor). The layout inside the outline is scaled from the site plan, whose proportions match the mapped outline:
- a ring of single-storey rooms with crenellated parapets round the block, about 6 m high (estimated from the
  photographs: arcade arches about 3.5 m, wall and parapet above);
- a large open courtyard in the southern half (planted, with the skylight pool of the hall below);
- in the northern half two former courtyards now covered by raised roofs, about 8.5 m (estimated from the aerial view,
  where they stand above the surrounding roofs and cast shadows on them);
- in the south wing a plain new stone volume facing the courtyard, about 8 m (photographs show it standing well above
  the arcaded wings), and to its east a court under a screen canopy, about 7 m (estimated).
No heights are published; all are estimates. Plan figures come from the mapped outline (published by OpenStreetMap)
and the site plan (scaled).

Frame: origin at the south-west corner of the mapped outline; `along` runs east-north-east (78.4 degrees) with the
south facade on the street; `n` is metres northward into the block (the frame's `out` is its negative).
"""


def draw(h):
    s = h.site(78.4, 25.2867478, 51.5285041)

    def ring(pts):
        return s.ring([(a, -n) for a, n in pts])

    def box(a0, a1, n0, n1):
        return ring([(a0, n0), (a1, n0), (a1, n1), (a0, n1)])

    def north(a):
        # the north edge of the mapped outline runs from (0, 69.5) to (47.9, 80.1)
        return 69.5 + (80.1 - 69.5) * a / 47.9

    W = 6.0                                   # the ring of rooms
    outline = ring([(0, 0), (47.9, 0), (47.9, 80.1), (0, 69.5)])
    p = [
        h.part(box(0, 47.9, 0, 17), 0, W),                                   # south wing
        h.part(box(0, 5, 17, 45), 0, W),                                     # west wing
        h.part(box(41.7, 47.9, 17, 45), 0, W),                               # east wing
        h.part(ring([(0, 45), (47.9, 45), (47.9, north(47.9)), (0, north(0))]), 0, W),   # northern half
        h.part(box(7.8, 22.7, 56, 69), W, 8.5),                              # covered court, west
        h.part(box(31, 43, 53.5, 73.5), W, 8.5),                             # covered court, east
        h.part(box(8, 28, 6, 17.5), W, 8.0),                                 # new stone volume on the courtyard
        h.part(box(32.6, 47.9, 6.6, 17), W, 7.0),                            # court under the screen canopy
    ]
    # the courtyard pool's skylight: a low glass box in front of the stone volume
    p.append(h.part(box(17, 25, 19, 22.5), 0, 0.8))
    g = [
        '...........',
        '#.#.#.#.#.#',
        '###########',
        '#.##.#.##.#',
        '#.##.#.##.#',
        '###########',
        '###########',
        '#.##...##.#',
        '#.##...##.#',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 348, 'g': g}
