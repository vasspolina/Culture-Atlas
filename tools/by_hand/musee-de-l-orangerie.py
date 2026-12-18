"""Musee de l'Orangerie, Paris (Firmin Bourgeois, 1852, finished by Louis Visconti; museum fitted out for Monet's
Nympheas by Camille Lefevre, 1927; rebuilt inside by Olivier Brochet, 2000 to 2006).

The old orangery of the Tuileries: one long stone hall on the Terrasse du Bord de l'Eau, glazed on its Seine side,
blind on the garden side, under a low hipped glass roof, with a pedimented end front at each end, the one towards the
place de la Concorde being the entrance (two pairs of Ionic columns before an arched door, pediment carved by
Gallois-Poignant). OpenStreetMap outlines it well, 102 m by 14.5 m with the column pairs standing out at both ends,
which agrees with the museum's plan (Wikimedia Commons, Musee de l'Orangerie plan en.svg); it gives one height, 14.1 m
with a 4.5 m hipped roof. Here the outline is kept, and the hall stands to its cornice with the glass roof on it, the
two end pediments and the column pairs added. No heights are published: the cornice at 9.6 m, the pediment apex at
11.8 m and the roof ridge at 14 m are estimated from photographs on Wikimedia Commons (the Concorde front close up, the
Seine front from the left bank, the garden side, the east front from the terrace), scaled by the end front's width;
they agree with OpenStreetMap's 14.1 m. `along` runs west-north-west, from the east end (along -50) to the Concorde
front (along +50); `out` runs north-north-east, from the glazed Seine side (out -7.6) to the garden side (out +6.8).
"""
# OpenStreetMap's outline of the hall, [lon, lat], kept as it is.
OUTLINE = [
    (2.323231, 48.863505), (2.323188, 48.863519), (2.32319, 48.863521), (2.323072, 48.86356), (2.32307, 48.863557),
    (2.32306, 48.863561), (2.323062, 48.863563), (2.322944, 48.863602), (2.322942, 48.863599), (2.322931, 48.863603),
    (2.322932, 48.863605), (2.322815, 48.863644), (2.322813, 48.863641), (2.322802, 48.863645),
    (2.322805, 48.863648), (2.322688, 48.863686), (2.322686, 48.863684), (2.322675, 48.863687), (2.322676, 48.86369),
    (2.322559, 48.863728), (2.322557, 48.863725), (2.322545, 48.863729), (2.322547, 48.863732), (2.32243, 48.86377),
    (2.322429, 48.863767), (2.322416, 48.863771), (2.322418, 48.863774), (2.322302, 48.863812), (2.3223, 48.863809),
    (2.322287, 48.863813), (2.32229, 48.863816), (2.322174, 48.863854), (2.322172, 48.863851), (2.322159, 48.863855),
    (2.322161, 48.863858), (2.322044, 48.863896), (2.322042, 48.863893), (2.321999, 48.863908),
    (2.322015, 48.863929), (2.321999, 48.863934), (2.322013, 48.863952), (2.322029, 48.863946),
    (2.322059, 48.863986), (2.322042, 48.863992), (2.322056, 48.86401), (2.322072, 48.864004), (2.322089, 48.864027),
    (2.322132, 48.864012), (2.32213, 48.86401), (2.322246, 48.863972), (2.322248, 48.863975), (2.32226, 48.863971),
    (2.322258, 48.863968), (2.322375, 48.863929), (2.322377, 48.863932), (2.322389, 48.863928),
    (2.322388, 48.863926), (2.322503, 48.863888), (2.322505, 48.86389), (2.322517, 48.863886), (2.322516, 48.863884),
    (2.322632, 48.863845), (2.322634, 48.863848), (2.32289, 48.863761), (2.322891, 48.863764), (2.323018, 48.863719),
    (2.32302, 48.863722), (2.323032, 48.863718), (2.32303, 48.863716), (2.323146, 48.863677), (2.323148, 48.86368),
    (2.32316, 48.863676), (2.323158, 48.863673), (2.32332, 48.863624), (2.323304, 48.863602), (2.323319, 48.863596),
    (2.323306, 48.863578), (2.32329, 48.863584), (2.323257, 48.863545), (2.323273, 48.863539), (2.32326, 48.863522),
    (2.323246, 48.863527), (2.323231, 48.863505)]


def draw(h):
    s = h.site(296.4, 48.86377, 2.32266)
    part = h.part
    outline = [[list(q) for q in OUTLINE]]
    o0, o1 = -7.6, 6.8
    p = []
    # The hall: stone walls to the cornice and the low hipped glass roof over its whole length.
    p.append(part(s.box(-50.4, 50.2, o0, o1), 0, 14.0, 4.4, 'hipped'))
    # The two end fronts, each a pediment over the full width of the hall, standing before the roof's hip.
    for a0, a1 in ((-50.4, -47.6), (47.4, 50.2)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 11.8, 2.2, 'gabled'))
    # The pairs of columns standing out from each end front, under the entablature.
    for a0, a1 in ((-51.8, -50.4), (50.2, 51.5)):
        for c0, c1 in ((-5.2, -2.9), (2.0, 4.3)):
            p.append(part(s.box(a0, a1, c0, c1), 0, 8.6))
    # The steps before the Concorde entrance.
    p.append(part(s.box(51.5, 53.0, -2.9, 2.0), 0, 0.6))
    # Its mark: the Concorde front, a pediment on two pairs of columns round the arched door.
    mark = ['.....#.....',
            '...##.##...',
            '.##.....##.',
            '###########',
            '...........',
            '##.#...#.##',
            '##..###..##',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '###########']
    # Seen from the south-west, between the Concorde and the river: the entrance front and the glazed Seine side.
    return {'o': outline, 'p': p, 'v': 70, 'g': mark}
