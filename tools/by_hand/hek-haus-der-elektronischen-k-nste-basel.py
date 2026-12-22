"""HEK (Haus der Elektronischen Künste Basel), Freilager-Platz 9, Dreispitz, Münchenstein.

The record is a foundation-run house for electronic art; by the organisation rule it is drawn as the building it
occupies: the southern of the two Oslo warehouses of the former Zollfreilager (customs free-warehouse), built 1926
(Federal building register, EGID 245050315: two storeys, 1,098 m2) and converted in 2014 by Rüdisühli Ibach
Architekten for the Christoph Merian Stiftung to house HEK and the Atelier Mondial residency programme (HEK reopened
there on 21 November 2014). A plain rendered two-storey block about 46 by 25 m with a flat roof set with skylights,
a raised loading platform under a cantilevered concrete canopy along the east front on Freilager-Platz, a second
dock canopy along the west side, and at the south end a tall steel shed roof over the entrance steps, lettered
ATELIERMONDIAL and HEK, which the two share. The tiled northern warehouse (Oslo-Strasse 8-10, FHNW) is a separate
building; OpenStreetMap puts the HEK name on it (way 160920128), but the address point of Freilager-Platz 9 and the
register entry fall in the southern block (way 671867392), and the photographs show the HEK lettering on it.

Sources: OpenStreetMap ways 671867392 (outline) and 357483211 (the steel canopy's ground); geo.admin.ch address
search and building register (Freilager-Platz 9, 1926, two storeys); swisstopo SWISSIMAGE orthophoto (flat green
roof with a grid of skylights, grey canopy strips east and west, the white canopy roof to the south); Commons
photographs 'HEK Aussenansicht 01 Foto-Franz-Wamhof.jpg' (the east front from the ENE, the canopy to its left),
'HeK Dreispitz (Basel).jpg' and 'House of Electronic Arts in Münchenstein, Switzerland 01.jpg' (the entrance under
the steel canopy from the south-east); de.wikipedia (architects, dates). Published: outline, storeys, year.
Estimated from the photographs: roof 10.5 m, platform 1.2 m, dock canopies at 4.6-5.0 m, steel canopy 6.6-7.3 m.

`along` runs NNW (bearing 352.7) up the east front from its south-east corner; `out` runs ENE, so the warehouse lies
at negative `out` (to -25 m) and the canopy south of it at negative `along`. The east front faces ENE over the
square, so the camera looks along 255, catching the entrance canopy at the south end.
"""

OUTLINE = [[7.6099483, 47.5326825], [7.6098715, 47.5330919], [7.6098315, 47.5330885], [7.6095416, 47.5330637],
           [7.6096184, 47.5326542], [7.6099483, 47.5326825]]
CANOPY = [[7.6099483, 47.5326825], [7.6096893, 47.5323664], [7.6096758, 47.5324368], [7.6096146, 47.5324313],
          [7.6095744, 47.5326504], [7.6096184, 47.5326542], [7.6099483, 47.5326825]]

ROOF = 10.5


def draw(h):
    s = h.site(352.7, 47.5326825, 7.6099483)
    p = h.part
    parts = [
        p(OUTLINE, 0, ROOF, 0, 'flat'),
        p(s.box(0, 46, 0, 3.0), 0, 1.2, 0, 'flat'),        # loading platform on the east front
        p(s.box(0, 46, 0, 4.5), 4.6, 5.0, 0, 'flat'),      # cantilevered dock canopy, east
        p(s.box(0, 46, -29.5, -25), 4.6, 5.0, 0, 'flat'),  # dock canopy, west
        p(CANOPY, 6.6, 7.3, 0, 'flat'),                    # steel entrance canopy, south
    ]
    # its slender steel posts along the open south-east edge
    for a, o in [(-6, -4.4), (-13, -9.5), (-20, -14.7), (-27, -19.9), (-31.5, -23.2)]:
        parts.append(p(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, 6.6, 0, 'flat'))
    return {
        'o': [OUTLINE],
        'p': parts,
        'v': 255,
        'g': [
            '...........',
            '...........',
            '...........',
            '###########',
            '#.##.##.###',
            '#.##.##.###',
            '###########',
            '###########',
            '#..#..#..##',
            '#..#..#..##',
            '###########',
        ],
    }
