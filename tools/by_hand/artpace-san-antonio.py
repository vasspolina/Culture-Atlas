"""Artpace San Antonio, 445 North Main Avenue (a 1920s Hudson automobile dealership, converted for Linda Pace by
Lake|Flato Architects and opened in 1995; a steel shade canopy with solar panels over the roof terrace, with a rooftop
bar, restrooms and storage, by Grasso Gay Architect, 2024 to 2025).

The block between North Main Avenue and North Flores Street on the south side of Savings Street. The old showroom
and gallery block runs the whole width, two storeys under a flat roof that is now a terrace under the solar canopy. At
the Main Avenue and Savings Street corner, the colour blocks Lake|Flato added: a red-based block with the yellow
"artpace" panel, a taller salmon stair or lift tower behind it, an open steel stair, and the olive-green block along
Savings Street. Between the corner block and the showroom the entrance is a small open court off Main Avenue. West of
the green block is an open courtyard with trees, and a low wing at the Flores Street corner. A low metal roof runs
along the whole south side, above the parking lot.

Sources: OpenStreetMap (way 81206016, named Artpace, Q4801400, with the address) for the outline; Esri World Imagery
and Bing aerial imagery at zoom 20, read in this file's frame, for the volumes, the courtyard, the tower top and the
south roof. The Esri image shows the solar canopy built; the older Bing image shows shade sails over the terrace. The
Wikimedia Commons photograph "Artpace san antonio.jpg" (6 Oct 2014, taken from the north-east across the corner)
shows the corner block, the salmon tower rising behind it, the stair and the green block. Artpace's own drawing of
the building on its directions map shows the same view, the two-storey showroom front on Main Avenue to the left.

Published: 18,000 sq ft (Artpace, Wikipedia); the rooftop canopy addition 3,915 sq ft (Texas Department of Licensing
and Regulation, TABS2025003084). Estimated from the photograph (a stop sign and concrete block courses for scale) and
the aerial shadows: the showroom 8.5 m; the green block 9 m; the corner block 10.5 m; the tower 13.5 m; the canopy at
12 m; the Flores Street wing 5 m; the south roof 4 m. The south roof is not in OpenStreetMap; whether its sides are
open is not known.

`along` runs east (bearing 84.3), along Savings Street and the long sides of the mapped outline, towards Main Avenue;
`out` runs south, away from Savings Street. The origin is the pin, which stands on the showroom roof, on the building.
"""


def draw(h):
    s = h.site(84.3)
    part = h.part
    showroom = s.ring([(-23.2, 8.5), (23.7, 8.5), (23.7, -7.1), (14.5, -7.1), (4.4, -7.2), (-10.2, -7.2),
                       (-10.2, -5.0), (-23.8, -5.0)])
    p = [
        part(showroom, 0, 8.5),                                   # the dealership's showroom and galleries
        part(s.ring([(-23.8, -5.0), (-10.2, -5.0), (-9.9, -14.7), (-24.2, -14.8)]), 0, 5.0),   # Flores Street wing
        part(s.box(4.3, 14.2, -17.9, -7.2), 0, 9.0),              # the olive-green block on Savings Street
        part(s.box(8.5, 12.0, -12.0, -7.2), 0, 13.5),             # the salmon tower behind the corner
        part(s.box(14.5, 22.8, -16.2, -11.8), 0, 10.5),           # the red and yellow corner block
        part(s.box(14.2, 18.8, -17.2, -15.4), 0, 9.5),            # the steel stair to the roof
        part(s.box(-22.5, 18.4, 8.5, 16.5), 0, 4.0),              # the low metal roof on the south side
        part(s.box(-12.0, -8.0, -6.0, -2.0), 8.5, 11.5),          # rooftop bar, restrooms and storage
        part(s.box(-22.5, -17.5, 4.5, 8.5), 8.5, 10.0),           # a plant room on the west roof
        part(s.box(-11.8, 18.4, -6.5, 8.3), 11.5, 12.0),          # the solar canopy over the terrace
    ]
    outline = s.ring([(-24.2, -14.8), (-23.2, 8.5), (-22.5, 8.5), (-22.5, 16.5), (18.4, 16.5), (18.4, 8.5),
                      (23.7, 8.5), (23.7, -7.1), (14.5, -7.1), (14.5, -11.8), (22.8, -11.8), (22.7, -15.9),
                      (18.8, -17.2), (18.8, -15.4), (14.2, -15.4), (14.2, -17.1), (4.2, -17.9), (4.4, -7.2),
                      (-10.2, -7.2), (-9.9, -14.7)])
    g = [
        '....##.....',
        '....##.....',
        '..####.....',
        '..####.....',
        '..####.####',
        '..####.####',
        '######.####',
        '######.####',
        '###########',
        '###########',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 225, 'g': g}
