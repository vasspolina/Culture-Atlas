"""Kunstmuseum Bern, Hodlerstrasse 8-12 (Eugen Stettler, 1876-79; extension by Atelier 5, 1983, behind the kept street
wall of the Salvisberg/Indermuehle wing of 1936).

Sources: OpenStreetMap's two footprints (way 289742245 "Kunstmuseum Bern", the Stettler building; way 44465116, the
Atelier 5 extension, tagged "Kunsthistorisches Seminar"), checked against the swisstopo SWISSIMAGE orthophoto (the
Stettler roof with its round skylight over the stair hall; the extension's flat roof with rows of pyramid skylights);
Wikimedia Commons photographs "Bern Kunstmuseum 4.jpg" (the street front, the Amiet sgraffito wall and the metal-clad
box above it), "Kunstmuseum Bern, exterior view.jpg" (the centre of the Stettler front) and "Kunsthaus di berna, ext.,
01.JPG" (from the north-west corner); de.wikipedia "Kunstmuseum Bern" for the history. The Atelier 5 wing is to be
replaced by the "Eiger" project (Schmidlin Architekten, competition 2024), building from about 2029: in December 2026
it still stands, so it is drawn.

No heights are published; all are estimated from the photographs against people, steps and the 17 m cornice: the
Stettler block about 17 m to the cornice (over the street), low hipped roofs to about 20 m, the vaulted metal roof over
the centre to about 21 m, the pedimented entrance pavilion to about 22 m, the round skylight over the stair hall about
4.5 m across; the street wall of 1936 about 8.5 m, the metal box of 1983 above and behind it about 14.5 m. The ground
falls steeply behind the building towards the Aare; the model stands everything on the street level.

`along` runs north-west along Hodlerstrasse from the Stettler building's south-east front corner; `out` runs north-east,
away from the street (the facade is at out = 0). The Stettler building is along 0 to 39, the extension along -39 to 0.
"""


def draw(h):
    s = h.site(312, 46.9510159, 7.4432071)
    part = h.part
    p = []
    # --- Stettler building, 1879 -------------------------------------------------------------------------------------
    # The main block, its two back corners stepped out (OSM footprint).
    p.append(part(s.box(0, 36, 0, 21.5), 0, 17.0))
    p.append(part(s.box(-3.0, 0, 11.8, 22.5), 0, 17.0))
    p.append(part(s.box(36, 39.2, 10.4, 21.2), 0, 17.0))
    # The cornice band and low hipped roofs over the two ends.
    p.append(part(s.box(-3.0, 11.3, 0.3, 22.4), 17.0, 19.8, 2.8, 'hipped'))
    p.append(part(s.box(27.5, 39.2, 0.3, 21.3), 17.0, 19.8, 2.8, 'hipped'))
    # The centre: the curved metal roof behind the statue niches, running back from the front.
    p.append(part(s.box(11.3, 27.5, 0.8, 20.5), 17.0, 21.0, 4.0, 'round'))
    # The round skylight over the stair hall.
    p.append(part(s.circle(20.0, 10.0, 4.5, 24), 19.0, 22.5, 2.5, 'dome'))
    # The two pedimented pavilions on the street front: the larger at the entrance end, the smaller south-east of the
    # statue niches. Deeper than wide, so their gables face the street.
    p.append(part(s.box(23.4, 28.3, -1.3, 7.0), 0, 21.8, 3.6, 'gabled'))
    p.append(part(s.box(6.7, 11.3, -0.7, 6.0), 0, 20.2, 3.0, 'gabled'))
    # The rusticated plinth and the broad entrance steps in front of the niches.
    p.append(part(s.box(11.3, 23.4, -6.0, 0), 0, 1.4))
    # --- Atelier 5 extension, 1983 ------------------------------------------------------------------------------------
    # The kept street wall of 1936 (the Amiet sgraffito) and, above and behind it, the sheet-metal box.
    p.append(part(s.box(-39.0, 0, 0.3, 3.5), 0, 8.5))
    p.append(part(s.box(-38.0, -0.8, 2.5, 32.5), 0, 14.5))
    p.append(part(s.box(-2.6, -0.8, 22.5, 31.3), 0, 12.0))
    # The roof's pyramid skylights, three rows of five (orthophoto).
    for o0 in (8.0, 16.0, 24.0):
        for a0 in (-35.0, -28.5, -22.0, -15.5, -9.0):
            p.append(part(s.box(a0, a0 + 5.0, o0, o0 + 5.0), 14.5, 16.3, 1.8, 'pyramidal'))
    # The ground both buildings cover, after OpenStreetMap's two footprints joined.
    o = s.ring([(-39.3, 0.9), (0, -0.2), (6.7, 0), (6.7, -0.7), (11.3, -0.7), (11.3, 0), (23.4, 0), (23.4, -1.3),
                (28.3, -1.3), (28.3, -1.0), (36.0, -1.0), (36.4, 10.4), (39.0, 10.4), (39.4, 21.2), (-1.1, 22.5),
                (-0.7, 31.3), (-2.4, 32.0), (-37.6, 33.2), (-38.0, 22.8), (-38.5, 22.9)])
    # Its mark: the Stettler front, pedimented pavilion and statue niches, the low wall of the extension to the right.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.##.#.#.###',
            '.##.#.#.###',
            '###########']
    # Seen from Hodlerstrasse: the camera looks north-east at the Stettler front.
    return {'o': [o], 'p': p, 'v': 42, 'g': mark}
