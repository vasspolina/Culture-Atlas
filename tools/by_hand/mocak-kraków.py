"""MOCAK, Museum of Contemporary Art in Kraków, ul. Lipowa 4, Zabłocie. Claudio Nardi (with Leonardo Maria Proli),
competition 2007, building handed over November 2010, opened May 2011, on the demolished part of Oskar Schindler's
enamel factory: a new building wrapped round six kept factory sheds, under one shed (sawtooth) roof that the old
workshops' roof was extended into.

Massing: a low hall about 70 by 60 m under parallel sawtooth teeth, its glazed south front (facing the brick
Schindler factory across a court) showing the teeth end-on; a narrow taller wing, dark Eternit cladding with a glazed
hall under a projecting canopy, running south to Lipowa Street, where the raw concrete wall with the letters MOCAK
stands at the corner.

Sources: the OpenStreetMap outline (way 153173384, "Muzeum Sztuki Współczesnej w Krakowie", wikidata Q11787222;
every corner below is from it, converted with Site.of); the museum's own building page (ground floor 3.9 m high, a
basement 4.5 to 6 m, the south concrete wall 10 m tall, the shed roof extended over the new part with skylights,
the south front a large glass wall); Wikipedia and Culture.pl (about 10,000 m2, the building kept no taller than its
neighbours). Photographs seen on Wikimedia Commons: "2727 MOCAK 2011" (the Lipowa corner: concrete wall, dark box,
glazed hall under the canopy), "MOCAK Museum of Contemporary Art in Krakow, fot. Rafał Sosin" (the glazed south
front with its sawtooth gables, five or more teeth, the brick factory reflected), "Kraków - MOCAK" (the wall).
Published: the 10 m wall, the 3.9 m ground floor. Estimated from the photographs: the teeth 10 m wide, 5.5 m at the
low edge and 9 m at the peak, each falling east from a steep west face; the Lipowa wing 10.5 m; the low entrance
link 4 m. The teeth are assumed to cover the whole hall, as the museum's text says; aerial detail of the north part
was not checked.

Frame: along runs with the hall's south front (bearing 103, east-south-east) from the pin; out runs square to it
towards Lipowa Street (bearing 193). The pin stands inside the hall.
"""

BEARING = 103
EAVE, PEAK = 5.5, 9.0       # sawtooth low edge and peak (estimated)
WING = 10.5                 # Lipowa wing, flat (estimated against the 10 m wall)

# The hall, cut into strips where the mapped north edge steps: (along from, along to, out north, out south).
HALL = [(-19.5, -12.1, -35.7, 14.0), (-12.1, -6.3, -38.8, 14.0), (-6.3, 0.1, -41.7, 14.0),
        (0.1, 18.7, -44.2, 14.0), (18.7, 27.7, -41.7, 14.0), (27.7, 34.3, -59.7, 14.0),
        (34.3, 36.0, -53.9, 14.0), (36.0, 50.3, -53.8, 8.4)]
TEETH = [-19.5, -9.5, 0.5, 10.5, 20.5, 30.5, 40.5, 50.3]


def draw(h):
    s = h.site(BEARING)
    p = []

    # Sawtooth hall: each tooth falls east (bearing 103) from its high west edge.
    for t0, t1 in zip(TEETH, TEETH[1:]):
        for a0, a1, o0, o1 in HALL:
            lo, hi = max(t0, a0), min(t1, a1)
            if hi - lo < 0.3:
                continue
            # the part of this tooth's slope over this strip: heights scale with where the strip sits in the tooth
            top = PEAK - (PEAK - EAVE) * (lo - t0) / (t1 - t0)
            low = PEAK - (PEAK - EAVE) * (hi - t0) / (t1 - t0)
            p.append([[s.box(lo, hi, o0, o1)], 0, round(top, 2), round(top - low, 2), 'skillion', BEARING, 0])

    # The Lipowa wing: dark box and glazed hall under one flat canopy roof.
    p.append(h.part(s.box(-19.3, -5.7, 14.0, 50.2), 0, WING))
    # The street front: a low link west of the wing, then the concrete MOCAK wall at the corner (10 m, published).
    p.append(h.part(s.box(-23.0, -19.3, 50.2, 54.3), 0, 4.0))
    p.append(h.part(s.box(-35.2, -23.0, 53.4, 54.3), 0, 10.0))
    p.append(h.part(s.box(-35.2, -23.0, 50.2, 53.4), 0, 4.0))

    outline = s.ring([(27.7, -41.7), (27.7, -59.8), (30.6, -59.6), (34.1, -59.5), (34.4, -54.0), (50.2, -53.6),
                      (50.4, 8.4), (43.3, 8.3), (36.3, 8.2), (36.0, 13.9), (-5.8, 14.0), (-5.5, 54.4),
                      (-35.2, 54.3), (-35.2, 50.0), (-14.9, 50.3), (-15.1, 32.0), (-19.2, 32.1), (-19.5, -35.7),
                      (-12.1, -35.6), (-11.9, -38.8), (-6.3, -38.7), (-6.4, -41.7), (0.1, -41.6), (0.3, -44.2),
                      (18.7, -44.2), (18.6, -41.6)])

    # Its mark: the concrete MOCAK wall on the left, the sawtooth hall behind.
    g = ["###.#..#..#",
         "###.##.##.#",
         "###.#######",
         "###.#######",
         "###.#######",
         "###########"]
    return {'o': [outline], 'p': p, 'v': 40, 'g': g}
