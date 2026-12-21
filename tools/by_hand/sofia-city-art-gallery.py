"""Sofia City Art Gallery, 1 General Gurko St., at the south-west corner of the City Garden: the former City Casino
(Naum Torbov, opened 1908; enlarged 1940; damaged in the bombing of 1944 and rebuilt in 1948 as an exhibition hall;
remodelled and enlarged 1973 to 1976 for the gallery, which opened there in 1977). Sources: the gallery's own pages on
the building and its history (sghg.bg), and four photographs on Wikimedia Commons, "Sofia City Art Gallery IMG 0562"
and "IMG 0648" (the entrance end on Knyaz Aleksandar I St.), "СГХГ, София.JPG" (the long front to the garden) and
"Sofia Center - panoramio - zonemars" (the far long side and the glass roof, from the south-west).

What they show is the building as the 1970s left it: a long, low exhibition hall. Each long front has a ground floor
of tall red bays between stone-coloured piers, a band of windows above it and a cornice with a red frieze; a long
glazed roof with sloping sides rises above the cornice over most of the length. The entrance is in the north-west
end, to Knyaz Aleksandar I St.: a red wall with three small windows high up, a white stone portal with three doors
below, and rusticated stone piers at its corners.

The outline is OpenStreetMap's (way 166213221, named Sofia City Art Gallery, wikidata Q12294210), squared to the
frame. Its garden side carries a strip about 4 m deep, which the photographs show as the row of red bays standing
forward of the window band; it is drawn as a lower front. No heights are published: all are estimated from the
photographs, against a storey of about 3.5 m and the doors of the entrance: cornice 11 m, the red bays of the garden
front 6.5 m, the glass roof 2.5 m above the cornice, the corner piers of the entrance end 11.5 m, the portal 5 m.

`along` runs south-east along the long fronts (bearing 128.8), from the entrance end (along = -24.5) to the end
towards the Grand Hotel Sofia (along = 22.9); `out` runs south-west, from the garden front (out = -17.9) to the far
long side (out = 14.1). The origin is the record's pin, which stands inside the building.
"""

CORNICE = 11.0
BAYS = 6.5
GLASS = 2.5


def draw(h):
    s = h.site(128.8, 42.694422, 23.324356)
    part = h.part
    outline = s.ring([
        (-24.5, -13.6), (-21.3, -13.6), (-21.3, -17.9), (17.5, -17.9), (17.5, -11.7), (22.9, -11.7), (22.9, 14.1),
        (-20.5, 14.1), (-20.5, 9.0), (-24.5, 9.0)])
    p = []
    # The hall, to the cornice.
    p.append(part(s.ring([
        (-24.5, -13.6), (17.5, -13.6), (17.5, -11.7), (22.9, -11.7), (22.9, 14.1), (-20.5, 14.1), (-20.5, 9.0),
        (-24.5, 9.0)]), 0, CORNICE))
    # The red bays of the garden front, standing forward of the window band.
    p.append(part(s.box(-21.3, 17.5, -17.9, -13.6), 0, BAYS))
    # The entrance end: rusticated corner piers, a little above the cornice, and the stone portal.
    p.append(part(s.box(-25.0, -21.0, -13.6, -10.6), 0, CORNICE + 0.5))
    p.append(part(s.box(-25.0, -21.0, 6.0, 9.0), 0, CORNICE + 0.5))
    p.append(part(s.box(-25.3, -24.5, -6.5, 1.9), 0, 5.0))
    # The long glass roof with sloping sides, set in from the cornice.
    p.append(part(s.box(-19.0, 19.5, -11.0, 11.5), CORNICE, CORNICE + GLASS, GLASS, 'hipped'))
    return {
        'o': [outline],
        'p': p,
        'v': 218.8,   # from the garden, looking south-west at the long front with its red bays
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
        ],
    }
