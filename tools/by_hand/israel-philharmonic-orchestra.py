"""Israel Philharmonic Orchestra: its home since 1957, Heichal HaTarbut (the Culture Palace; the Fredric R. Mann
Auditorium, since its 2011-2013 renovation the Charles Bronfman Auditorium) on Habima Square, Tel Aviv. Architects Dov
Karmi with Zeev and Yaakov Rechter (opened 1957); renovated by Kolker Kolker Epstein, who kept the exterior. The Habima
Theatre and the Helena Rubinstein Pavilion on the same square are separate buildings, drawn (the theatre) in
habima-theatre.py, and are not part of this drawing.

Sources: OpenStreetMap's outline of the hall (way 1019055536, Heichal HaTarbut, Wikidata Q555316) and of the auditorium
inside it (way 842380487, building part, the Lowy Concert Hall), both of which fit Google's aerial view (the fan-shaped
grey roof, wide end towards the square, on a lighter two-storey base); photographs on Wikimedia Commons: "Heichal
Hatarbut Tel Aviv 2023.jpg" and "Charles Bronfman Auditorium.jpg" (the front from the square, square on), "היכל התרבות
2014.jpg" (the front from far off, with the shallow roof above the stone drum), "Heichal Hatarbut on a sunny day.jpg"
(from the garden in the square), "Tel Aviv Hall of Culture.jpg" (the back corner at the street crossing, a colonnade of
two-storey columns under the canopy on one side).

The building: a two-storey base of foyers wrapping the hall under one flat concrete roof slab that overhangs the walls;
along the front to the square a glazed upper foyer behind a balcony, the ground floor set back behind a row of columns,
and at the west end of the front an open bay under the slab; from it rises the stone-clad drum of the auditorium, a fan
in plan, faceted, widest towards the square, under a shallow roof. No height is published that I found; all heights are
estimated from the photographs, by the front's proportions against its mapped 69 m length: ground floor 4 m, the
balcony slab 4 to 4.6 m, the roof slab 10 to 11.5 m, the drum's walls 17.5 m, the roof's top about 20 m. The colonnade
on the east side (about 4 m deep) is placed from the street-corner photograph, taken from the north-east crossing.

Outline: OpenStreetMap's, which fits the aerial view. Positions are in metres in a frame at the pin: `along` runs
east-south-east (bearing 103) with the front, `out` runs square to it towards Habima Square (south-south-west); the front
is at out 44.8, the back at out -36.7. The pin stands on the building, inside the auditorium.
"""

RING = [[34.7798571, 32.0738426], [34.7804646, 32.073723], [34.7802691, 32.0730105], [34.7795588, 32.0731504],
        [34.7795695, 32.0731893], [34.779607, 32.0733375], [34.7797394, 32.0736052], [34.7798571, 32.0738426]]

HALL = [[34.7799636, 32.0737059], [34.7796872, 32.0733601], [34.7797286, 32.0733199], [34.7797838, 32.0732822],
        [34.7798451, 32.0732575], [34.7799279, 32.0732329], [34.7800183, 32.0732147], [34.7801241, 32.0732082],
        [34.7802789, 32.0732147], [34.780229, 32.0736555], [34.7801921, 32.0736765], [34.7801394, 32.0736953],
        [34.7800672, 32.0737083], [34.7800095, 32.0737075], [34.7799636, 32.0737059]]


def draw(h):
    s = h.site(103)
    P = h.part
    parts = [
        # the base of foyers, behind the front zone and inside the east colonnade
        P(s.ring([(-25.2, -36.7), (29.6, -36.7), (29.6, 38.0), (-35.4, 38.0), (-35.6, 23.3), (-30.1, -8.5)]), 0, 10),
        # the flat roof slab over the whole base, overhanging the front and the east colonnade
        P([[p[0], p[1]] for p in RING], 10, 11.5),
        # the front: glazed upper foyer behind the balcony, ground floor set back behind the columns
        P(s.box(-24.0, 29.6, 38.0, 43.2), 4.6, 10),
        P(s.box(-24.0, 29.6, 38.0, 41.0), 0, 4.0),
        # the balcony slab along the whole front
        P(s.box(-35.3, 33.5, 38.0, 44.8), 4.0, 4.6),
        # the auditorium's stone drum and its shallow roof
        P(HALL, 11.5, 17.5),
        P(HALL, 17.5, 20, 2.5, 'dome'),
    ]
    # the ground-floor columns along the front, under the balcony
    for a in (-30.0, -19.0, -8.0, 3.0, 14.0, 25.0):
        parts.append(P(s.box(a - 0.45, a + 0.45, 43.6, 44.5), 0, 4.0))
    # the two-storey columns of the open west bay, under the roof slab
    for o in (39.0, 43.6):
        parts.append(P(s.box(-29.9, -29.0, o - 0.45, o + 0.45), 4.6, 10))
    # the colonnade of two-storey columns along the east side
    for o in (-32.0, -22.0, -12.0, -2.0, 8.0, 18.0, 28.0, 38.0):
        parts.append(P(s.box(32.4, 33.3, o - 0.45, o + 0.45), 0, 10))
    return {
        'o': [RING],
        'p': parts,
        'v': 13,
        'g': [
            "...........",
            "...#####...",
            "..#######..",
            "..#######..",
            "###########",
            "#.#.#.#.#.#",
            "#.#.#.#.#.#",
            "###########",
            ".#..#..#..#",
            ".#..#..#..#",
            "###########",
        ],
    }
