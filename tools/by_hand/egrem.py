"""EGREM (Empresa de Grabaciones y Ediciones Musicales), Havana: its head office, the Casa Matriz, Calle 3ra No. 1008
between Calles 10 and 12, Miramar, Playa. The record label's studios (Areito, in Centro Habana, and the Calle 18
studio) stand elsewhere; the pin is on the head office, so the head office is drawn.

A plain block of about three storeys, set back about 17 m from the axis of 3ra Avenida behind a front garden, on the
north-west side of the avenue, the second lot from the corner of Calle 10. It runs deep into the lot, square to the
avenue: about 12 m of front and 23 m deep. The roof is flat and painted red, with a parapet; at the back (north-west)
end a light rooftop structure (stair house or plant) stands on it. The long south-west wall shows a regular grid of
windows. To the north-east, 3 m away, stands a larger four-storey grey office block on the corner of Calle 10 (not
EGREM's, not drawn here).

Sources: OpenStreetMap (node 4269938704, "EGREM", description "Casa Matriz", addr 3ra 1008, amenity studio; its
mapper moved it onto building way 448378153 in October 2016, twelve days after the footprints were traced; the way's
outline is used as it is); EcuRed and the UNESCO LACULT directory for the address; Esri World Imagery (zoom 19, an
oblique view from the south-west that shows the red roof, the rooftop structure and the window rows of the south-west
wall). No street-level photograph of the building was found, so the architect and the date are unknown.

Published: nothing about the building itself, only the address. Plan: the mapped outline (traced on the roof).
Estimated from the aerial view: three storeys (two to three rows of windows show on the leaning south-west wall above
the trees, its lean about 5 m against about 9 m for the four-storey corner block), so the roof at 10.5 m, a 0.8 m
parapet, the rooftop structure about 6 by 5 m to 13 m at the back end.

`along` runs north-east along the street front, from the front's south corner (along = 0) to its east corner
(along = 11.6); `out` runs south-east, out of the front towards 3ra Avenida, so the building lies at negative out.
The pin stands on the building, at its front, about 1 m inside the south corner.
"""
import math

S_FRONT = [-82.4184302, 23.1272157]   # front (south-east face), south corner
E_FRONT = [-82.4183432, 23.1272829]   # front, east corner
E_BACK = [-82.4184856, 23.1274388]    # back (north-west face), east corner
S_BACK = [-82.4185726, 23.1273715]    # back, south corner
OUTLINE = [S_FRONT, S_BACK, E_BACK, E_FRONT, S_FRONT]

ROOF = 10.5
PARAPET = 11.3
TOP = 13.0


def draw(h):
    k = math.cos(math.radians(S_FRONT[1])) * 111320
    bearing = math.degrees(math.atan2((E_FRONT[0] - S_FRONT[0]) * k, (E_FRONT[1] - S_FRONT[1]) * 111320))
    s = h.site(bearing, S_FRONT[1], S_FRONT[0])
    part = h.part
    w = s.of(E_FRONT)[0]                    # front width, about 11.6 m
    depth = -s.of(S_BACK)[1]                # depth, about 23 m
    t = 0.4                                 # parapet thickness
    p = [part(OUTLINE, 0, ROOF)]
    # The parapet round the flat roof.
    p.append(part(s.box(0, w, -t, 0), ROOF, PARAPET))
    p.append(part(s.box(0, w, -depth, -depth + t), ROOF, PARAPET))
    p.append(part(s.box(0, t, -depth + t, -t), ROOF, PARAPET))
    p.append(part(s.box(w - t, w, -depth + t, -t), ROOF, PARAPET))
    # The rooftop structure at the back end, nearer the south-west side.
    p.append(part(s.box(1.0, 7.0, -depth + 1.0, -depth + 6.0), ROOF, TOP))
    # Water tanks beside it.
    p.append(part(s.circle(9.0, -depth + 2.8, 0.9, 16), ROOF, 12.0))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 335,
        'g': [
            '...........',
            '..###......',
            '..###......',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '...........',
        ],
    }
