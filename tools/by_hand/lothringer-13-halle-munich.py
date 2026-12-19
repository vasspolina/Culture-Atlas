"""Lothringer 13 Halle, Lothringer Straße 13, Munich-Haidhausen: the city's hall for contemporary art (Kulturreferat
der Landeshauptstadt München), opened in 1980 as the "Künstlerwerkstatt" in a former engine-grinding works
(Motorenschleiferei) behind the street houses. No architect or construction date for the factory hall was found.

The record stands for the exhibition hall, which is a back building (Hintergebäude, city of Munich), reached through
the gateway of the street house and the courtyard. OpenStreetMap places the arts-centre node, and the record's pin,
on the rear wing of the four-storey house at no. 13 (way 114891536), where the second city space, FLORIDA
Lothringer 13, is mapped too. The hall itself is the single-storey industrial block right behind that wing: ways
916703196 (building=industrial, 1 level, 464 m2) and 114880209 (industrial, 1 level, 134 m2), an L of about 600 m2,
against the published "about 700 m2" of exhibition space. The Bavarian open-data orthophoto (DOP40) shows both
under one pale ribbed roof of skylight strips that run north-west to south-east, unlike the dark flat roofs of the
three-storey block to the north-east (way 122483982) and of the house's rear wing; the outline is taken from the two
OSM ways, which match the orthophoto to about 1 m. The courtyard with trees and ivy lies south-west of the hall.

Photographs seen: courtyard entrance with the glazed steel door and industrial windows, the view through the
gateway to the glazed hall front, and three interior views (selection-magazin.de, 2024): one open hall on white
columns under steel lattice trusses and white roof boarding. Published: the floor area (about 700 m2). Estimated:
everything else. Walls to the eaves 5.5 m (truss soffit about 4.3 m, about 2.5 times a standing visitor, plus the
trusses and roof). The skylight strips are drawn as four low gabled lanterns, 2.5 m wide and 1.1 m high, at the
spacing the orthophoto shows; their profile is not seen in any photograph.

Frame: h.site(45) at the pin: `along` runs north-east, away from Lothringer Straße, `out` runs south-east, parallel
to the street, in metres. The hall's courtyard front is at along 15.8.
"""

# The hall's outline: OSM ways 916703196 and 114880209 joined, [lon, lat], going round.
OUTLINE = [
    [11.5983607, 48.1276897], [11.5984370, 48.1277406], [11.5984049, 48.1277578], [11.5983145, 48.1278187],
    [11.5984787, 48.1279258], [11.5983598, 48.1279968], [11.5981131, 48.1280075], [11.5981114, 48.1279664],
    [11.5980275, 48.1279133], [11.5981925, 48.1278021],
]
EAVE = 5.5
LANTERN_W, LANTERN_H = 2.5, 1.1
# Skylight lanterns: (along of the middle, out from, out to), clear of the walls by about 1 m.
LANTERNS = [
    (19.8, -30.5, 2.4),     # runs on over the south-east arm (way 114880209)
    (25.8, -30.5, -10.2),
    (31.8, -28.0, -10.2),
    (37.4, -21.5, -10.2),   # shortened by the slanting north wall
]


def draw(h):
    s = h.site(45)
    part = h.part
    ring = [[round(x, 7), round(y, 7)] for x, y in OUTLINE] + [[round(OUTLINE[0][0], 7), round(OUTLINE[0][1], 7)]]
    p = [part(ring, 0, EAVE)]
    for a, o0, o1 in LANTERNS:
        p.append(part(s.box(a - LANTERN_W / 2, a + LANTERN_W / 2, o0, o1), EAVE, EAVE + LANTERN_H, LANTERN_H, 'gabled'))
    return {
        'o': [ring],
        'p': p,
        'v': 45,    # looking north-east, at the courtyard front
        'g': [
            '.#...#...#.',
            '###########',
            '#.........#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#....#....#',
            '###########',
        ],
    }
