"""National Polytechnical Museum, ul. Opalchenska 66, Sofia: a two-storey hall behind a white wall, reached from
Opalchenska street through its yard. The upper storey stands forward over the ground floor, with a band of windows
between two white bands; the entrance is in the set-back bay at the north-west corner; a third, narrower storey rises
from the middle of the flat roof.

No survey heights are open for Sofia. Solved from two photographs of the entrance front taken together, against the
length of its set-back bay on the aerial: door sill 0.6 m, underside of the upper storey 4.7 m, window band 6.4 to 8.9 m,
top of the parapet 10.6 m, to about 0.4 m, above the yard at the steps. The storey on the roof is about 4 m higher: its
shadow was measured on three aerials (Esri, 2022 to 2026). Plan from the same aerials; OpenStreetMap's outline (way
166216234) misses the strip along the west side.
Estimated: the low terrace at the south-west corner, 5 m high, known from above only. The street side to the east has
been seen only from above, and is drawn plain.

`along` runs east-south-east, from the yard to Sredna gora street (bearing 101.6); `out` runs south-south-west.
"""


def draw(h):
    s = h.site(101.6, 42.70404, 23.31197)
    b, ring, part = s.box, s.ring, h.part

    def plan(w, nw):
        return ring([(nw, -21.2), (11.3, -21.2), (11.3, -15.9), (13.2, -15.9), (13.2, 19.3), (-10, 19.3), (-10, 11), (w, 11), (w, -15.9), (nw, -15.9)])

    return {
        'o': [ring([(-12.9, -21.2), (11.3, -21.2), (11.3, -15.9), (13.2, -15.9), (13.2, 19.3), (-14.4, 19.3), (-14.9, 11), (-14.9, -15.9), (-12.9, -15.9)])],
        'p': [
            part(plan(-12.95, -12.9), 0, 4.7),
            part(plan(-14.9, -12.9), 4.7, 10.6),
            # The storey on the roof.
            part(b(-6.3, 6.3, -16.4, 14.2), 10.6, 14.2),
            # The low terrace at the south-west corner.
            part(b(-14.4, -10, 11, 19.3), 0, 5),
            # The steps and the canopy over the door.
            part(b(-13.5, -12.9, -20.2, -16.2), 0, .62), part(b(-13.9, -13.5, -20.2, -16.2), 0, .45),
            part(b(-14.3, -13.9, -20.2, -16.2), 0, .3), part(b(-14.7, -14.3, -20.2, -16.2), 0, .15),
            part(b(-14, -12.9, -21, -16.2), 4.1, 4.35),
        ],
        'v': 130,
        'g': ['...........',
              '...######..',
              '...######..',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '###########',
              '.#..#######',
              '.#..#######'],
    }
