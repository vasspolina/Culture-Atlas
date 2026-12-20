"""Center for Cultural Decontamination (CZKD), Paviljon Veljković, Birčaninova 21, Belgrade.

The record is an organisation. It works in the Veljković family property at Birčaninova 21: the corner house
(Kuća porodice Veljković, built by Franjo Všetečki and bought by Stojan Veljković in 1883, academic style, architect
unknown), the low courtyard buildings (1878-1883) and the art pavilion built in the courtyard in 1931 (Vojislav Đokić and Aleksandar Gavrilović), which gave
the place its name. The house is a protected monument (SK 92). It stands on the south corner of Birčaninova and
Kralja Milutina and has two identical street facades, so the camera looks north at that corner.

Sources: OpenStreetMap way 393224005 "Павиљон Вељковић" (amenity arts_centre, 3 levels, 19 x 18.5 m), whose outline is
used for the house; the courtyard ways 1365341888 (1 level), 1365341889 (2 levels, holds OSM's CZKD node) and
1365341890 (no levels), used as mapped; sr.wikipedia "Кућа породице Вељковић"; Wikimedia Commons category "Kuća
porodice Veljković" (the street corner, both street facades, the courtyard side with a projecting stair bay, the
pillared porch, the two-storey courtyard house with a hipped roof, the one-storey courtyard wing). Esri World Imagery is
too blurred and leaning here to read more than one roof block over the house.
Published: two storeys over a raised basement (ground floor and one upper floor), the dates. Estimated: every height
(eaves 12 m, low hipped roof 2.5 m; courtyard house 7 m, drawn flat; one-storey wings 4.5 m). Which courtyard volume is the 1931
pavilion is not established, so the courtyard is drawn only as OSM maps it, at the heights the photographs show.

No metric frame is used: every ring is OpenStreetMap's, in [lon, lat]. The house's long sides run at bearings 42 and
129 degrees; Birčaninova passes its south-west side, Kralja Milutina its south-east side.
"""

HOUSE = [[20.4635507, 44.8021643], [20.4637119, 44.8022928], [20.4638909, 44.8021894], [20.4637362, 44.8020577]]
YARD_LOW = [[20.4634428, 44.8024814], [20.463588, 44.802388], [20.4637376, 44.802505], [20.4636599, 44.8025551],
            [20.4635924, 44.8025985]]
YARD_HOUSE = [[20.463588, 44.802388], [20.4636694, 44.8023369], [20.4637694, 44.8024166], [20.4638105, 44.8023907],
              [20.4638594, 44.8024297], [20.4637376, 44.802505]]
YARD_SHED = [[20.4636599, 44.8025551], [20.4637738, 44.80264], [20.4638498, 44.8025887], [20.4637376, 44.802505]]


def draw(h):
    def ring(pts):
        r = [[round(x, 7), round(y, 7)] for x, y in pts]
        return r + [r[0]]
    house = ring(HOUSE)
    parts = [
        h.part(house, 0, 14.5, 2.5, 'hipped'),          # the corner house, eaves ~12 m
        h.part(ring(YARD_HOUSE), 0, 7.0),                # two-storey courtyard house (its hipped roof on an L plan drawn flat)
        h.part(ring(YARD_LOW), 0, 4.5, 1.2, 'gabled'),    # one-storey courtyard wing
        h.part(ring(YARD_SHED), 0, 4.0),                  # small one-storey block at the back
    ]
    outline = [house, ring(YARD_HOUSE), ring(YARD_LOW), ring(YARD_SHED)]
    g = [
        '...........',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': outline, 'p': parts, 'v': 0, 'g': g}
