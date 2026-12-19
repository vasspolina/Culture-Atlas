"""Powell Hall, now the Jack C. Taylor Music Center, 718 North Grand Boulevard, St. Louis: the home of the Saint Louis
Symphony Orchestra (Rapp and Rapp, 1925, as the St. Louis Theatre; a concert hall since 1968; addition by Snøhetta with
Christner Architects, 2025).

Sources: OpenStreetMap's footprint (way 202425813, named for the hall, height 28), which fits Snøhetta's level 1 plan
and is kept as it is; the plan and the two sections published with the project on ArchDaily (2025), measured against
their 40-foot scale bars; Sam Fentress's photographs from the plaza at Grand Boulevard and Samuel Shepard Drive
(Dezeen, ArchDaily); Esri World Imagery for the roofs. From the sections: the hall's roof ridge at about 27.6 m and its
eaves at 22.6 m, the Grand Boulevard front at about 23 m, the stage and office block behind the hall at 28.5 m with two
small roof houses, the one-storey dressing rooms at 4.8 m, the education centre at 12.4 m and the new lobby at 13.5 to
15.3 m in the middle of its span. Estimated from the photographs: the addition's saddle-shaped top, rising to about
17.5 m at its west corner and 17 m over the east side of the great arch, then falling to about 7.5 m at its east end.
Estimated from the aerial view only: the service strip along Delmar Boulevard (9 m), the loading dock (7 m) and the
plant house at the northeast corner (13 m). The 64,000 square feet of the addition are published (SLSO, Snøhetta).

`along` runs east from the Grand Boulevard front along Delmar Boulevard (bearing 119.3), from the hall's northwest
corner at Grand and Delmar; `out` runs south, away from Delmar, towards the plaza. The old hall fills out = 0 to 45;
Snøhetta's shells stand south of it, from along = 10 to 66.
"""


def draw(h):
    s = h.site(119.3, 38.6405547, -90.2302891)
    part = h.part
    p = []
    # The ground: OpenStreetMap's outline, which follows the plan (the scalloped shells on the plaza side included).
    outline = [(0.0, 44.9), (0.0, 0.1), (15.4, 0.0), (43.3, 0.0), (43.2, -4.3), (84.4, -7.3), (99.8, -6.9), (99.8, 5.6),
               (90.6, 5.4), (90.3, 10.3), (90.2, 53.9), (65.6, 53.7), (65.5, 56.6), (65.4, 59.5), (62.4, 59.9),
               (59.2, 60.8), (56.0, 62.3), (53.2, 64.3), (51.4, 65.7), (47.7, 64.7), (43.7, 63.8), (39.1, 63.4),
               (34.2, 63.7), (29.0, 64.5), (24.6, 65.4), (22.1, 62.3), (19.0, 59.6), (18.0, 58.9), (16.2, 57.6),
               (13.1, 55.9), (10.0, 54.8), (9.8, 44.9)]
    o = s.ring(outline)
    # The plaza side of the shells, as `out` at a given `along`.
    edge = outline[outline.index((65.6, 53.7)):][::-1][:-1]     # from along 10 to 65.6

    def south(a):
        for (a0, o0), (a1, o1) in zip(edge, edge[1:]):
            if a0 <= a <= a1:
                return o0 + (o1 - o0) * (a - a0) / max(a1 - a0, 1e-9)
        return edge[-1][1] if a > edge[-1][0] else edge[0][1]

    # The 1925 front on Grand Boulevard, the auditorium under its low hipped roof, and the stage and office block behind.
    p.append(part(s.box(0, 6, 0, 44.9), 0, 23.0))
    p.append([[s.box(6, 44, 0, 44.9)], 0, 27.6, 5.0, 'hipped', None, 1])
    p.append(part(s.box(44, 56, -4.4, 44.9), 0, 28.5))
    for o0 in (13.5, 24.0):                                       # the two little roof houses seen in both sections
        p.append(part(s.box(47.5, 52.5, o0, o0 + 5), 28.5, 30.8, 1.3, 'pyramidal'))
    p.append(part(s.box(53, 55.5, 35, 37.5), 28.5, 33.0))          # the chimney
    # The back of house to the east: a taller strip along Delmar, the dressing rooms, the loading dock, the plant house.
    p.append(part(s.ring([(56, -5.2), (84.4, -7.3), (90.3, -7.1), (90.3, 8), (56, 8)]), 0, 9.0))
    p.append(part(s.box(90.3, 99.8, -6.9, 5.6), 0, 7.0))
    p.append(part(s.box(56, 90.3, 8, 35), 0, 4.8))
    p.append(part(s.box(82, 89, -6, 2), 9.0, 13.0))
    # Snøhetta's eastern addition: the education and learning centre, and the link beside the shells.
    p.append(part(s.box(65.6, 90.2, 35, 53.8), 0, 12.4))
    p.append(part(s.box(56, 65.6, 35, 45), 0, 12.0))
    # The shells: slices of the lobby wing, high at the west corner and over the arch's east side, sagging between,
    # and dropping to the low arch at the east end.
    tops = [(9.8, 14, 17.5), (14, 19, 16.8), (19, 25, 16.0), (25, 31, 15.3), (31, 37, 15.0), (37, 42, 15.5),
            (42, 47, 16.8), (47, 51, 15.5), (51, 55, 13.0), (55, 59, 11.0), (59, 62.5, 9.0), (62.5, 65.6, 7.5)]
    for a0, a1, top in tops:
        inner = [x for x, _ in edge if a0 < x < a1]
        west = (10.0, 54.8) if a0 == 9.8 else (a0, south(a0))     # the outline's first corner turns at along 10
        ring = [(a0, 44.9), (a1, 44.9), (a1, south(a1))] + [(x, south(x)) for x in reversed(inner)] + [west]
        p.append(part(s.ring(ring), 0, top))
    # The mark: the old front's tall corner tower beside the shell, its top sagging between two points, its great arch.
    mark = ['##.........',
            '##........#',
            '###......##',
            '#####..####',
            '###########',
            '#####.#####',
            '####...####',
            '###.....###',
            '###.....###']
    # Seen from the plaza at Grand and Samuel Shepard Drive: the camera looks northeast at the shells and the old front.
    return {'o': [o], 'p': p, 'v': 45, 'g': mark}
