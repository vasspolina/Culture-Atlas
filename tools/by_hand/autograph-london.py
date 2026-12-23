"""Autograph at Rivington Place, Shoreditch, London. David Adjaye (Adjaye Associates), commissioned in 2002 by
Autograph ABP and Iniva, opened October 2007. Autograph owns and runs the building (organisation rule: it has a
building of its own, so it is drawn).

A five-storey block in dark grey precast concrete on a narrow corner plot: the short front on Rivington Street
(south), the long front with the entrance halfway along on the alley Rivington Place (east). The facades carry a grid
of eight rows of openings for five floors, a double-height glazed gallery at the south-east corner. The roof is a row
of north-light saw teeth running east-west across the block: each tooth slopes up from the south to a ridge and drops
vertically on its north side; the photograph shows eight of them in profile along the east front.

Sources: OpenStreetMap way 163827701 (name Rivington Place, tourism gallery, wikidata Q7338890, 7 levels), whose
outline is drawn as it is: a 25.4 by 11 m south part and a 10.3 by 7.8 m north part set back on the west, together
about 360 m2, which fits the published 1,445 m2 over five floors. Wikipedia (five storeys, 1,445 m2, its coordinates
fall on this way). Adjaye Associates' project page and press texts (eight rows of openings, three-storey entrance
atrium). Photograph seen: Wikimedia Commons "Rivington place psi.jpg" (2012, from the south-east corner).
Published: five storeys, the floor area. Estimated from the photograph: parapet 20 m, saw teeth 3 m higher (23 m),
eight teeth over the full length.

The record's assets/buildings/autograph-london.json had matched the Black & White Building (74 Rivington Street),
on the south side of Rivington Street; that outline is not used. The record pin (51.526, -0.079) lies on that
building, about 45 m south-east of Rivington Place (51.52645, -0.07940).

Frame: along runs north (bearing 355.5) up the east front on Rivington Place from the south-east corner; out runs
east, so the building lies at negative out. Corners are the mapped ones, converted with Site.of.
"""

BEARING = 355.5
EAVE = 20.0    # parapet, estimated
TOOTH = 3.0    # saw-tooth height above the parapet, estimated
N_TEETH = 8

# Mapped corners (along, out): south part 0..25.4, west edge about -11.1; north part 25.4..35.7, west edge -7.8.
OUTLINE = [(0.0, 0.0), (-0.1, -10.2), (-0.1, -11.6), (9.0, -11.2), (24.1, -11.0), (25.4, -11.0), (25.3, -7.9),
           (35.9, -7.7), (35.6, 0.0), (25.6, 0.0)]
STEP = 25.4


def draw(h):
    s = h.site(BEARING, 51.526296, -0.079307)
    o = s.ring(OUTLINE)
    p = [[[o], 0, EAVE, 0, 'flat', None, 0]]

    def west(a):
        return -11.1 if a < STEP else -7.8

    length = 35.7
    pitch = length / N_TEETH
    for i in range(N_TEETH):
        a0, a1 = round(i * pitch, 2), round((i + 1) * pitch, 2)
        if a0 < STEP < a1:
            pts = [(a0, 0.0), (a1, 0.0), (a1, -7.8), (STEP, -7.8), (STEP, -11.1), (a0, -11.1)]
        else:
            w = west(a0 + 0.01)
            pts = [(a0, 0.0), (a1, 0.0), (a1, w), (a0, w)]
        # Each tooth rises northward to a ridge on its north edge: the slope falls to the south.
        p.append([[s.ring(pts)], EAVE, EAVE + TOOTH, TOOTH, 'skillion', (BEARING + 180) % 360, 0])

    return {
        'o': [o],
        'p': p,
        'v': 310,   # from the south-east corner, looking north-west: the short south front and the long east front
        'g': [
            '.#..#..#..#',
            '##.##.##.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#...#.#.#.#',
            '#...#######',
        ],
    }
