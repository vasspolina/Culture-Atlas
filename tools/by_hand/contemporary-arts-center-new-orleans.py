"""Contemporary Arts Center, 900 Camp Street, New Orleans (a 1905 brick warehouse at the south-east corner of Camp
and St Joseph Streets in the Warehouse District; the arts center moved in in 1976/77, the building was renovated for
it in 1990 and given to it by Sydney Besthoff in 1999; the third and fourth floors were rebuilt as the co-working
space The Shop by Eskew+Dumez+Ripple in 2017). One four-storey block: red brick on the two street fronts with a tall
rusticated ground floor, round-arched windows on the top floor and a deep white bracketed cornice; plain brick on the
south side towards Andrew Higgins Drive, where the cornice wraps round only two bays.

Sources: cacno.org (four-storey building, four galleries, a 150-seat theatre; the 1905 date and the 1990
renovation); ENR and Architectural Record on The Shop (four storeys, the CAC on floors one and two, a four-storey
atrium reopened behind the Camp Street entrance, skylights, a cooling tower on the roof; "100,000-square-foot"
warehouse at the corner of Camp and St. Joseph). Wikimedia Commons photographs: "Contemporary Arts Center New
Orleans.jpg" and "The Contemporary Arts Center, New Orleans (55151866258).jpg" (from the Camp / St Joseph corner:
both fronts, about sixteen bays each, four storeys, cornice), "CACCampSt30Nov07.jpg" (from the south-west, 2007: the
plain south wall with the painted name, the cornice turning two bays onto it), "Camp Street, New Orleans Central
Business District, 16 September 2021 - 02.jpg" (the Camp Street front looking south). Esri World Imagery, compared
with the OpenStreetMap streets: one flat roof over the whole block, leaning about 10 m north and 4 m east (so the
roof stands about 20 m up), a raised skylight near the Camp Street side, mechanical plant in the north-east corner.

Plan: the CAC's share of OpenStreetMap way 328026365 (assets/buildings/<id>.json), which runs on south over the
National WWII Museum's pavilion on Andrew Higgins Drive and east over a low gabled building on St Joseph Street; both
are left out here (the low building's roof does not lean in the imagery, so it is a separate, lower building). The
east wall (out 31) is taken from the imagery; the street fronts and the south wall are the mapped ones (about 62 m on
Camp Street, 42 m on St Joseph Street). No height is published (OpenStreetMap gives 16.8 m from four levels).
Estimates, from the photographs (tall ground floor about a third of the wall) and the roof's lean: walls 18 m, the
cornice 17.4 to 18.6 m standing 0.8 m proud of the two street fronts, the skylight to 20.4 m, the cooling tower to
22.5 m.

`along` runs north-north-east (bearing 15) up Camp Street from the record's pin, which is on the building; `out` runs
square to it, east-south-east along St Joseph Street. The Camp Street front is at out -11.3 (from along -26.3 to the
St Joseph corner at along 20.1) and out -9.8 for its last 15 m to the south wall at along -41.8.
"""

BODY = [(20.1, -11.3), (20.1, 31.0), (-41.7, 31.0), (-41.8, -9.8), (-26.3, -9.8), (-26.3, -11.1)]
# the cornice: the roof's edge pushed 0.8 m out over Camp Street and St Joseph Street
CORNICE = [(20.9, -12.1), (20.9, 31.0), (-41.7, 31.0), (-41.8, -10.6), (-26.3, -10.6), (-26.3, -11.9)]


def draw(h):
    s = h.site(15, 29.9438, -90.07077)
    part = h.part
    o = s.ring(BODY)
    p = [
        part(o, 0, 18.0),
        part(s.ring(CORNICE), 17.4, 18.6),
        part(s.box(-17.6, -9.6, -2.0, 6.0), 18.6, 20.4),     # the raised skylight over the atrium
        part(s.box(10.0, 17.0, 22.0, 29.0), 18.6, 22.5),     # cooling tower and plant
    ]
    g = [
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#..#...#..#',
        '#..#...#..#',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 150, 'g': g}
