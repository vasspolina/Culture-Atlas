"""Museo Frida Kahlo, La Casa Azul, Londres 247 at the corner of Ignacio Allende, Coyoacán (house built by Guillermo
Kahlo, 1904; wing on Allende by Diego Rivera, mid-1940s; stone studio wing by Rivera with Juan O'Gorman, 1946; museum
since 1958).

The house is single-storey and stands on the north-east corner of Londres and Allende. Its rooms run along both
streets and round a red-floored patio, which is now under large trees. At the north end of the Allende range is the
1946 wing, two storeys of black basalt round a small court that opens east onto the garden. Frida's studio, with its
tall windows, is upstairs on the court's south side. The garden lies east and north of the house behind high blue
walls. Neither the garden, its walls nor its stepped pyramid is drawn.

Sources: the museum's own history, "The Blue House" (800 m2 built on a 1,200 m2 lot; garden lot of 1,040 m2 bought
in 1937-38; the basalt studio of 1946), and Spanish Wikipedia's "Museo Frida Kahlo" (single storey with a flat roof
on a low basement; C plan round a patio; kitchen window on the Allende front; studio built over the former service
patio, with a basalt stair beside the kitchen). Esri World Imagery and Bing aerials at zoom 19 agree to about 1.5 m.
They show the Allende range 9.8 m deep and 39 m long from the corner. The Londres range is 5 m deep, and its east
part is hidden under trees. A dark open court, about 4.5 by 5.5 m, sits in the north part of the Allende range. A
shadow line crosses the roof 12.7 m north of the pin, where the two-storey wing begins. The
patio's red floor shows beside the Allende range. Photographs seen on Wikimedia Commons: "Fachada Museo Frida
Kahlo", "Museo Frida Kahlo (exterior)", the corner views in "MX México DF (Coyoacan) 0410 042/043", "Frida Kahlo
Museum CDMX 20251126 panorama" (the patio), and "Vista a Estudio, desde el Jardín del Museo", "StairwayCasaAzul"
and "Mexico City (Mexico, June-December 2018) - 220" (the stone wing seen from the garden). Estimated: the
Londres front about 17 m from the corner to the gate pilaster and about 5.4 m high, scaled from its door-height
windows and the people in front; the stone wing about 7.8 m, from its two floors. OpenStreetMap maps only a rough
31 by 33 m square for the lot. Its west side is right, but it runs 3 m into Londres and stops 8 m short of the
wing's north end. It is not used.

Frame: h.site(78) at the record's pin, 19.35514, -99.16236. `along` runs east along Londres, `out` runs
south-south-east, square to it, towards Londres. The Allende front is at along = -14.8 and the Londres front at
out = +13.8. The pin is in the patio, about 5 m east of the Allende range.
"""

LAT, LON = 19.35514, -99.16236

W = -14.8      # the Allende front
S = 13.8       # the Londres front
N = -25.3      # the north end of the Allende range
STEP = -12.7   # where the two-storey stone wing begins
LOW, HIGH = 5.4, 7.8


def draw(h):
    s = h.site(78, LAT, LON)
    part = h.part
    p = []
    # The 1904 house, one storey under a flat roof: the Londres range from the corner to the gate, and the Allende
    # range up to the stone wing. The Allende range is 9.8 m deep, and narrower by the patio's corner.
    p.append(part(s.box(W, 2.5, 8.8, S), 0, LOW))
    p.append(part(s.box(W, -8.0, 0.0, 8.8), 0, LOW))
    p.append(part(s.box(W, -5.0, STEP, 0.0), 0, LOW))
    # The 1946 basalt wing, two storeys round a small court that opens east onto the garden. The studio is on the
    # court's south side, the back range with the terrace and stair is on Allende, and bedrooms are on the north side.
    ca0, ca1, co0, co1 = -11.5, -7.0, -22.5, -17.0
    p.append(part(s.box(W, ca0, N, STEP), 0, HIGH))            # back range on Allende
    p.append(part(s.box(ca0, -5.0, co1, STEP), 0, HIGH))       # the studio
    p.append(part(s.box(ca0, -5.0, N, co0), 0, HIGH - 0.6))    # the north rooms
    p.append(part(s.box(ca1, -5.0, co0, co1), 0, 1.2))         # the low stone wall closing the court to the garden

    ring = [(W, N), (-5.0, N), (-5.0, 0.0), (-8.0, 0.0), (-8.0, 8.8), (2.5, 8.8), (2.5, S), (W, S)]
    o = s.ring(ring)
    # Its mark: the Londres front, four tall windows and the gate under its raised sign, the stone wing behind.
    mark = ['###........',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Londres, as in the photographs of the front: the camera looks north-north-west, a little round
    # towards the Allende corner.
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
