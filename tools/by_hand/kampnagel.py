"""Kampnagel, Jarrestrasse 20, Hamburg-Winterhude: the halls of the former Nagel & Kaemp crane and machine works
(factory on the site from 1865, the halls of about 1900 to the 1950s), a performing arts centre since 1981, with the
halls renovated in the 1990s. A renovation by Lacaton & Vassal began in 2026 (southern halls first, then the northern
ones). The existing halls stay; the new "K7" planned over the foyers and the residence house are left out because
they are not built yet.

OpenStreetMap outlines the hall block well (way "Kampnagel", Jarrestrasse 20, about 11,700 square metres; the aerial
image matches it) but gives no heights. The halls lie in two directions. The northern pair follows Jarrestrasse
(bearing 81): a strip about 22 m deep with the box office, the restaurant at its west end and rehearsal stage 6a at
its east end, and south of it the tall gabled bay of hall k6, 28 m wide, whose west gable on the piazza, with its
large glazed panel and the [k] sign, is the view everyone knows. The southern halls (k1 to k4, P1 and the others)
follow the canal side (bearing 74): long parallel bays with low pitched roofs and a flat-roofed bay full of roof
lights next to k6 (out = -57 to -24 in frame S), a slightly higher middle bay (-24 to -12) and the brick bay on the
south front (-12 to 0), and a two-storey glazed foyer on the piazza. The roof lights are placed from the aerial image.

Sources: the Kampnagel site plan (Wikimedia Commons "Karte Kampnagel-Gelaende.svg", which names k6, the box office
and foyer, the restaurant, 6a and the Vorhalle, with the southern halls marked as a building site); Commons photographs
of the k6 gable from the piazza ("Kampnagel (Hamburg 2012).JPG", "Kampnagel aussen (c) Frederik Roeh.JPG",
"Hh-kampnagel1.jpg"), of the box office, of the brick south front ("Hh-kampnagel3.jpg") and of the east road with the
crane ("Hh-kampnagel4.jpg"); Esri World Imagery for the roof lines (the shadow k6 throws on the strip, the north and
south slopes, the solar panels on the south slopes); the Kampnagel renovation sheet of 30 Sep 2025 for the phases.
Published: none of the heights. Plan positions come from the mapped outline and the aerial image. Estimated: the k6
bay with eaves at 14 m and ridge at 18 m (from the gable's proportions in two photographs, 28 m wide); the north strip
11 m (the lower section beside the gable, and a shadow about 5 m deep that k6 throws on it); the box office and
restaurant 5 m; the brick bay on the south side with eaves at 8 m (window and door heights in the photograph); the
flat-roofed bay about 10 m (the east wall seen beside a car), the middle bay eaves at 11 m and ridge at 13.5 m; the
glazed foyer 7.5 m.

Two frames. `N` (bearing 80.8) starts at the corner where the north strip meets the restaurant: `along` runs east
along Jarrestrasse, `out` runs south; the strip is out = -22 to 0, the k6 bay out = 0 to 28, and the k6 gable stands at
along = 15. `S` (bearing 74.1) starts at the south-west corner of the block: `along` runs east-north-east along the
canal side, `out` runs south-south-east, so the block lies at out = 0 (the south front) to about -57, and the east end
at along = 152. The pin stands on the southern halls, about 25 m south of k6.
"""


def draw(h):
    N = h.site(80.8, 53.5835015, 10.0212116)
    S = h.site(74.1, 53.5827173, 10.0207353)
    part = h.part
    outline = [[[10.0205023, 53.5832111], [10.0207353, 53.5827173], [10.0229611, 53.5830933], [10.0227915, 53.5834171],
                [10.0225939, 53.5838348], [10.0216298, 53.5837434], [10.021102, 53.5836966], [10.0211218, 53.5835865],
                [10.0211406, 53.5835873], [10.0211569, 53.5834981], [10.0212116, 53.5835015], [10.0214352, 53.5835229],
                [10.0214989, 53.5832738], [10.0213778, 53.583264], [10.0212262, 53.5832525], [10.0212115, 53.583328],
                [10.0208278, 53.5832676], [10.0208396, 53.5832304], [10.0208187, 53.5832283], [10.0208233, 53.5832064],
                [10.0207503, 53.583198], [10.0207274, 53.5832464], [10.0205023, 53.5832111]]]
    o = outline[0]
    ne, se_k6, k6_sw = o[4], o[3], o[12]     # the north-east corner, the k6 bay's south-east corner, the gable's south end
    p = []

    def ring(pts):
        return pts + [pts[0]]
    # East end of the strip and of the k6 bay, on the slanting east wall (between the mapped corners 4 and 3).
    east0 = N.at(98.6, 0)
    # The box office and restaurant, low, at the west end of the strip (the white roof in the aerial image).
    p.append(part(ring([o[6], o[7], o[8], o[9], o[10], N.at(15, 0), N.at(15, -22.4)]), 0, 5.0))
    # The north strip: foyer and 6a, along Jarrestrasse.
    p.append(part(ring([N.at(15, -22.4), ne, east0, N.at(15, 0)]), 0, 11.0))
    # Its three roof lights, over the foyer.
    for a in (69.0, 76.0, 83.5):
        p.append(part(N.box(a - 1.5, a + 1.5, -12.0, -3.0), 11.0, 12.4, 1.4, 'gabled'))
    # Hall k6 and the Vorhalle under one gabled roof; its west gable faces the piazza.
    p.append(part(ring([N.at(15, 0), east0, se_k6, k6_sw]), 0, 18.0, 4.0, 'gabled'))
    # The southern halls. Next to k6, a flat-roofed bay with rows of roof lights.
    p.append(part(ring([S.at(0.3, -57.1), S.at(15.6, -57.0), S.at(15.6, -48.4), o[14], o[13], k6_sw, se_k6,
                        S.at(152.0, -24.0), S.at(0.2, -24.0)]), 0, 10.0))
    for a in (50.0, 59.5, 69.5, 79.5, 84.5, 89.5, 94.5, 110.5, 115.0, 120.5, 125.5):
        p.append(part(S.box(a - 1.4, a + 1.4, -41.0, -35.0), 10.0, 11.2, 1.2, 'gabled'))
    for a in (130.5, 140.5, 150.0):
        p.append(part(S.box(a - 1.4, a + 1.4, -36.0, -25.0), 10.0, 11.4, 1.4, 'gabled'))
    # The glazed foyer on the piazza (at the south-west corner of the piazza).
    p.append(part(ring([S.at(15.6, -57.0), o[15], o[14], S.at(15.6, -48.4)]), 0, 7.5))
    # The middle bay, pitched and a little higher: a dark north slope in the aerial image, solar panels to the south.
    p.append(part(S.box(0.1, 152.1, -24.0, -12.0), 0, 13.5, 2.5, 'gabled'))
    # The brick bay on the south front, with the crane runway along its eaves.
    p.append(part(S.box(0.0, 152.6, -12.0, 0.0), 0, 10.5, 2.5, 'gabled'))
    # Its mark: the k6 gable with its glazed panel and the sign.
    mark = ['.....#.....',
            '...##.##...',
            '.##.....##.',
            '#.........#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########']
    # From the piazza, looking east at the k6 gable.
    return {'o': outline, 'p': p, 'v': 81, 'g': mark}
