"""Palais de la Porte Dorée, 293 avenue Daumesnil, Paris 12e: built as the Musée permanent des Colonies for the 1931
Colonial Exhibition by Albert Laprade (with Léon Jaussely), Art Deco; the bas-relief behind its colonnade is by Alfred
Janniot; the tropical aquarium has been on its lower ground floor since it opened. Today the Musée national de
l'histoire de l'immigration and the Aquarium tropical.

Sources: OpenStreetMap (way 62819702, "Palais de la Porte Dorée", cadastre outline, 4 levels), Esri World Imagery (the
roof from above), Wikimedia Commons photographs of the front from the south-west ("Palais Porte Doree Facade.jpg",
"Palais de la Porte Dorée @ Paris (8525332402).jpg") and from the south-east by the entrance stair ("Palais Porte
Doree Facade droite.jpg"), and the French Wikipedia article. Published: the bas-relief is 90 m wide and 13 m high;
the building is perfectly symmetrical; light enters the blind central spaces through stepped glass pyramids and the
top-floor galleries through roof lights. Not published, so estimated: the podium 4 m above the forecourt (about 26
steps), the colonnade's pillars to 17.5 m, the projecting roof slab over them to 19.5 m, the rest of the building 18 m, the roof
lights 1 to 1.5 m, the central stepped pyramid to 22 m; the 21 pillars across the front are counted roughly from the
photographs and spaced evenly.

The mapped outline is right and kept: a front range 88.3 m long and 18 m deep facing the avenue Daumesnil to the
south-south-west, with the entrance bay (along 37.4 to 50.8) standing 1.4 m forward, and the body behind it 81.3 m
wide reaching 65 m back. From the aerial view: a copper flat roof all round, a ring of round roof lights along the two
sides and the front, low vaults at the back and behind the front row, two flat glass roofs either side of the middle,
and the large stepped glass pyramid in the centre over the old festival hall's wing.

`along` runs west-north-west along the front (bearing 297.7) from its east corner; `out` runs north-north-east, back
into the building, so the colonnade stands at out = 0, the relief wall at 4.5 and the back front at about 60 to 65.
"""


def draw(h):
    s = h.site(297.69, 48.8348422, 2.409731)
    part = h.part
    p = []
    L = 88.3
    # The podium the colonnade stands on, with the entrance bay 1.4 m forward.
    p.append(part(s.box(0, L, 0, 4.5), 0, 4.0))
    p.append(part(s.box(37.4, 50.8, -1.4, 0), 0, 4.0))
    # The entrance stair down to the forecourt, in two flights.
    p.append(part(s.box(38.4, 49.8, -9.0, -1.4), 0, 2.0))
    p.append(part(s.box(38.8, 49.4, -5.2, -1.4), 2.0, 4.0))
    # The front range behind the colonnade: the wall carrying Janniot's relief at out 4.5.
    p.append(part(s.box(0, L, 4.5, 18.0), 0, 18.0))
    # The colonnade: square pillars across the front.
    n = 21
    for i in range(n):
        a = 0.6 + (L - 1.2) * i / (n - 1)
        p.append(part(s.box(a - 0.55, a + 0.55, 0.2, 1.3), 4.0, 17.5))
    # The deep projecting roof slab over the colonnade, forward over the entrance bay too.
    p.append(part(s.box(-1.5, L + 1.5, -1.8, 6.0), 17.5, 19.5))
    p.append(part(s.box(37.0, 51.2, -3.2, -1.8), 17.5, 19.5))
    # The body behind, narrower than the front, its back front stepped (mapped).
    body = s.ring([(3.6, 18.0), (3.7, 65.0), (14.2, 65.0), (14.3, 60.2), (32.3, 60.4), (32.4, 61.4), (56.8, 61.2),
                   (56.8, 60.2), (74.8, 59.7), (74.8, 64.4), (84.9, 64.4), (84.9, 18.0)])
    p.append(part(body, 0, 18.0))
    # Round roof lights: down both sides, along the front, the large ones at the corners.
    for a in (8.5, 79.8):
        for o in (25.0, 32.0, 39.0, 46.0, 53.0, 60.0):
            p.append(part(s.circle(a, o, 3.1, 20), 18.0, 19.5, 1.5, 'dome'))
        p.append(part(s.circle(a, 14.0, 4.6, 24), 18.0, 21.0, 1.5, 'dome'))
    for a in (17.5, 24.5, 31.5, 56.8, 63.8, 70.8):
        p.append(part(s.circle(a, 11.0, 3.0, 20), 18.0, 19.5, 1.5, 'dome'))
    # Low vaults behind the front row and along the back.
    for a0, a1 in ((17.0, 42.0), (46.3, 71.3)):
        p.append(part(s.box(a0, a1, 15.5, 21.5), 18.0, 20.0, 2.0, 'round'))
        p.append(part(s.box(a0, a1, 53.0, 59.0), 18.0, 20.0, 2.0, 'round'))
    # The two flat glass roofs either side of the middle.
    for a0, a1 in ((16.5, 30.5), (57.8, 71.8)):
        p.append(part(s.box(a0, a1, 26.0, 49.0), 18.0, 19.0, 1.0, 'hipped'))
    # The stepped glass pyramid in the centre.
    for i in range(4):
        r = 12.0 - 2.8 * i
        p.append(part(s.box(44.15 - r, 44.15 + r, 38.0 - r, 38.0 + r), 18.0 + i, 19.0 + i))
    # The ground it covers, as OpenStreetMap outlines it.
    o = s.ring([(0.0, 0.0), (0.0, 18.0), (3.6, 17.9), (3.7, 65.0), (14.2, 65.0), (14.3, 60.2), (32.3, 60.4),
                (32.4, 61.4), (56.8, 61.2), (56.8, 60.2), (74.8, 59.7), (74.8, 64.4), (85.2, 64.4), (84.9, 17.4),
                (88.5, 17.4), (88.3, 0.0), (50.8, 0.0), (50.8, -1.4), (37.4, -1.4), (37.4, 0.2)])
    # Its mark: the front, the roof slab over the colonnade on its podium, the stair in the middle.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '....###....',
            '...#####...']
    # Seen from the avenue Daumesnil: the camera looks north-north-east at the colonnade.
    return {'o': [o], 'p': p, 'v': 27.7, 'g': mark}
