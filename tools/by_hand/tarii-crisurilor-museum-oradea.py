"""Muzeul Tarii Crisurilor, Calea Armatei Romane 1/A, Oradea: the former cadet school, a 128 m long block in its own park.

A main range of four floors over a half-basement faces the park to the north-east. Its middle steps forward and up under an attic, a
hipped roof and a pediment; the two ends turn back as long arms, each finished by a cross block. Behind the middle, a lower link leads
to a hall under a hipped roof.

Plan: OpenStreetMap way 81495785, which fits the 2025 Esri aerial and the 130 m length an article of the museum gives
(biharea.mtariicrisurilor.ro, Tamas 2012). OpenStreetMap wrongly names this building the Baroque Palace, which stands elsewhere.
Heights: solved from two photographs of the front together (booktes.com, mtariicrisurilor.ro) with the photographer's eye at 1.6 m,
good to about 0.6 m: range eaves 21.4, ridge 25.3; middle cornice 23.2, attic 25.5, pediment 29.1, ridge about 31. The shadow in the
aerial agrees with the eaves.
Estimated: the hall (eaves 14.5, from its shadow) and its roof, the link and the low flat roofs beside it, the tops of the end roofs.
Left out: chimneys, dormers, the portal's columns and shields, two small outside stairs in the courts.

`along` runs south-south-east along the front, `out` runs back from it; 0, 0 is 47.04945, 21.9238.
"""


def draw(h):
    s = h.site(150, 47.04945, 21.9238)
    P = h.part

    def roof(box, eave, top, shape, facing):
        q = P(s.box(*box), eave, top, round(top - eave, 2), shape)
        q[5] = facing
        return q
    B = s.box
    p = [
        # The main range and its roof; the ends under hipped roofs of their own.
        P(B(-63.4, 64.8, 0.6, 14.5), 0, 21.4),
        roof((-49.5, -13.0, 0.2, 14.9), 21.4, 25.3, 'gabled', 240), roof((14.4, 51.0, 0.2, 14.9), 21.4, 25.3, 'gabled', 240),
        P(B(-63.7, -50.0, -0.1, 14.5), 0, 21.6), P(B(51.4, 65.1, -0.1, 14.5), 0, 21.6),
        roof((-64.1, -49.5, -0.5, 14.9), 21.6, 26.0, 'hipped', 240), roof((51.0, 65.5, -0.5, 14.9), 21.6, 26.0, 'hipped', 240),
        # The middle: cornice, attic, hipped roof, pediment, porch.
        P(B(-13.4, 14.7, -1.0, 16.5), 0, 23.2), P(B(-12.9, 14.2, -0.8, 16.2), 23.2, 25.5),
        roof((-12.9, 14.2, -0.4, 16.2), 25.5, 31.0, 'hipped', 240), roof((-4.6, 5.6, -0.9, 6.5), 25.5, 29.1, 'gabled', 150),
        P(B(-5.0, 6.0, -2.4, -1.0), 0, 8.4),
        # The arms, and the cross blocks at their ends.
        P(B(-63.4, -50.4, 14.5, 37.1), 0, 21.4), roof((-63.8, -50.0, 11.0, 48.6), 21.4, 25.3, 'gabled', 150),
        P(B(51.8, 64.8, 14.5, 37.1), 0, 21.4), roof((51.4, 65.2, 11.0, 48.6), 21.4, 25.3, 'gabled', 150),
        P(B(-63.4, -42.0, 37.1, 55.4), 0, 21.4), roof((-63.8, -41.6, 47.4, 55.9), 21.4, 24.8, 'hipped', 240),
        roof((-50.0, -41.6, 36.7, 40.5), 21.4, 23.4, 'skillion', 60),
        P(B(43.5, 64.8, 37.1, 55.4), 0, 21.4), roof((43.1, 65.2, 47.4, 55.9), 21.4, 24.8, 'hipped', 240),
        roof((43.1, 51.4, 36.7, 40.5), 21.4, 23.4, 'skillion', 60),
        # The link, the low rooms beside it, and the hall.
        P(B(-5.5, 5.5, 16.5, 30.0), 0, 14.0), roof((-5.9, 5.9, 16.5, 30.0), 14.0, 18.0, 'gabled', 150),
        P(B(-11.5, -5.5, 16.5, 23.5), 0, 9.0), P(B(5.5, 12.0, 16.5, 24.5), 0, 9.0),
        P(B(-20.0, -12.5, 24.8, 29.5), 0, 5.0), P(B(5.5, 14.5, 24.5, 29.5), 0, 5.0),
        P(B(-20.0, 16.5, 29.5, 46.5), 0, 14.5), roof((-20.5, 17.0, 29.0, 47.0), 14.5, 20.0, 'hipped', 240)]
    o = s.ring([(-63.4, 0.6), (-13.4, 0.6), (-13.4, -1.0), (14.7, -1.0), (14.7, 0.6), (64.8, 0.6), (64.8, 55.4), (43.5, 55.4),
                (43.5, 37.1), (51.8, 37.1), (51.8, 14.5), (14.7, 14.5), (14.7, 29.5), (16.5, 29.5), (16.5, 46.5), (-20.0, 46.5),
                (-20.0, 24.8), (-13.4, 24.8), (-13.4, 14.5), (-50.4, 14.5), (-50.4, 37.1), (-42.0, 37.1), (-42.0, 55.4),
                (-63.4, 55.4)])
    return {'o': [o], 'p': p, 'v': 268,
            'g': ['.....#.....',
                  '....###....',
                  '...#####...',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#####.#####']}
