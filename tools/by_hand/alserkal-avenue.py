"""Alserkal Avenue, Al Quoz, Dubai: drawn as Concrete, Alserkal's own events venue (OMA, partner Iyad Alsaka; local
architect CVTEC; opened March 2017).

The record stands for the whole district, about 90 converted warehouses. Only Alserkal's main venue is drawn here.
Concrete stands on the south-west side of The Yard, the district's turfed square. Existing warehouses were converted:
the side walls are sprayed with dark concrete mixed with glass and mirror aggregate, and the front onto The Yard
was replaced with polycarbonate cladding, with tall doors at both ends. Inside are four movable walls, 8 m high, under
two linear skylights. The record's pin (25.14187, 55.22558) falls on the service lane about 57 m south-east of the
building. The model stands where the building stands: its centre is 25.14224, 55.22514.

Sources: OpenStreetMap way 494285651 (building=retail, 2 levels, no name), a box of 19.7 by 25.7 m. It matches the
bright square roof beside the green square on the Bing aerial, and the outline is taken from it as it is. Photographs
seen: ArchDaily's set by Mohamed Somji (front exterior from The Yard, side exterior, exploded axonometric, model).
Published: 1,250 m2 (Dezeen, ArchDaily; probably counts more than the box drawn here), 600 m2 (Wikipedia), 8 m walls
(Dezeen). Estimated from the front photograph, scaled to the people in it: the polycarbonate front stands about 9 m high,
with two raised boxes about 11 m high. One box is at the south-east end (left as seen from The Yard), and the other
is just north-west of the middle. How far back the raised boxes run is not seen; they are drawn to just short of the
back wall, over the skylit bays.

Frame: h.site(126) at the north corner of the mapped outline, `along` runs south-east along the front onto The Yard
(0 at the north corner, 19.7 at the east corner), `out` runs south-west into the building (0 at the front, 25.7 at
the back), in metres.
"""

RING = [[55.2251369, 25.1423833], [55.2252941, 25.1422777], [55.2251413, 25.1420914],
        [55.2249842, 25.1421971], [55.2251369, 25.1423833]]


def draw(h):
    s = h.site(126, RING[0][1], RING[0][0])
    W, D = 19.7, 25.7          # front length, depth
    parts = [
        h.part([s.at(*s.of(p)) for p in RING], 0, 9.0, 0, 'flat'),     # the converted warehouses, polycarbonate front
        h.part(s.box(14.4, W, 0, D - 3.0), 9.0, 11.0, 0, 'flat'),       # raised box at the south-east end
        h.part(s.box(4.7, 9.9, 0, D - 3.0), 9.0, 11.0, 0, 'flat'),      # raised box north-west of the middle
    ]
    return {
        'o': [RING],
        'p': parts,
        'v': 216,              # camera looks south-west at the polycarbonate front across The Yard
        'g': ["###..####..",
              "###########",
              "#.#######.#",
              "#.#######.#",
              "#.#######.#",
              "#.#######.#",
              "###########"],
    }
