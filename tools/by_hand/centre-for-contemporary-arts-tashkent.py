"""Centre for Contemporary Arts Tashkent (CCA Tashkent), Amir Temur 2nd passage, Mirabad district, Tashkent: the
1912 tram depot and diesel power station by Wilhelm Heinzelmann, a yellow-brick basilica hall with four corner turrets,
and the two lower floors of its 1912 administration building, into which Studio KO set a new self-supporting volume of
dark exposed-aggregate concrete; reopened as the art centre on 6 September 2026.

Which building: the record is an art centre run by the Uzbekistan Art and Culture Development Foundation; by the
organisation rule it is drawn as the buildings it occupies, which it alone uses: the diesel hall (OpenStreetMap
relation 3412518, 'Центр современного искусства', old name 'Дизельная', on which the pin stands) and the administration
building with the new concrete volume east of it on the same street front (OSM way 172120602, number 49), joined by a
gate wall, with the curved wing Studio KO calls the 'comma' closing the courtyard between them on the east.

Sources: the OSM hall outline and its building parts (the glass ridge lantern, the corner piers and turret spires);
Studio KO's aerial render of the complex from the street (ArchDaily); photographs by BCDF Studio on designboom (the
concrete volume rising over the brick admin building, its street front, the hall's long side and turret behind the
gate wall) and Euronews (the hall's buttressed long wall and a turret); Kursiv (the hall inside: one tall space under a
steel truss gabled roof with a glazed ridge); Google satellite imagery taken during construction (the concrete
volume's square roof and the curved wing), shifted about 8 m west to agree with the OSM outlines. Published: dates,
architects, OSM's 15 m hall and 17 m lantern, roof angle 21 degrees. Estimated from the photographs: hall walls 11.5 m
with the gabled roof to 15 m, lantern 13.5 to 17 m, turrets to 17.5 m; admin building two storeys at 9.5 m; the
concrete volume 15 m, about half the brick height again above the cornice; the comma wing 6.5 m outside, 4 m inside.

`along` runs east-north-east (bearing 70) with the street front, the hall's north gable end; `out` runs south-south-east
into the site, so the street fronts stand at out = -23.2 and the hall's south end at out = 19.9. The origin is the pin,
the middle of the hall.
"""


def draw(h):
    s = h.site(70)
    P = h.part
    parts = []

    # the diesel hall: brick walls, a gabled roof at 21 degrees, a glazed ridge lantern
    parts.append(P(s.box(-9.0, 9.0, -23.2, 19.9), 0, 15.0, 3.5, 'gabled'))
    parts.append(P(s.box(-2.0, 2.0, -18.0, 16.4), 13.5, 17.0, 0.8, 'gabled'))
    # corner turrets: square piers rising past the parapet, octagonal stage, pointed spire
    for a, o in ((-9.0, -23.2), (9.0, -23.2), (-9.0, 19.9), (9.0, 19.9)):
        parts.append(P(s.box(a - 0.9, a + 0.9, o - 0.9, o + 0.9), 0, 13.0))
        parts.append(P(s.circle(a, o, 0.8, 8), 13.0, 17.5, 3.5, 'pyramidal'))
    # the stepped gable parapets over both ends
    for o0, o1 in ((-23.4, -22.6), (19.3, 20.1)):
        parts.append(P(s.box(-4.5, 4.5, o0, o1), 11.5, 15.8, 1.5, 'gabled'))
    # small brick porch at the hall's north-east corner
    parts.append(P(s.box(9.0, 12.9, -23.1, -15.3), 0, 5.0, 1.2, 'gabled'))
    # gate wall between the hall and the administration building
    parts.append(P(s.box(12.9, 17.7, -16.2, -15.6), 0, 3.5))

    # administration building: two brick storeys kept round the new volume
    parts.append(P(s.box(17.7, 40.7, -23.2, -8.1), 0, 9.5))
    # Studio KO's concrete volume rising through it
    parts.append(P(s.box(19.2, 42.2, -22.4, -9.6), 0, 15.0))

    # the 'comma': a curved wing closing the courtyard on the east, higher on its outer edge
    outer = [(36.8, -9.6), (42.2, -9.6), (44.0, 0.0), (41.5, 10.0), (35.5, 19.0), (25.5, 26.0), (14.6, 28.6)]
    mid = [(36.0, -8.0), (38.5, 0.0), (36.5, 8.5), (31.5, 15.5), (23.0, 21.0), (14.6, 23.5)]
    inner = [(33.0, -8.0), (33.0, 0.0), (31.0, 7.0), (27.0, 12.5), (21.0, 16.5), (14.6, 18.6)]
    parts.append(P(s.ring(outer + list(reversed(mid))), 0, 6.5))
    parts.append(P(s.ring(mid + list(reversed(inner))), 0, 4.0))

    o = [s.box(-9.0, 9.0, -23.2, 19.9), s.box(9.0, 12.9, -23.1, -15.3), s.box(17.7, 42.2, -23.2, -8.1),
         s.ring(outer + list(reversed(inner)))]
    g = ['.#.......#.',
         '.#...#...#.',
         '###.###.###',
         '.#.#####.#.',
         '.##.....##.',
         '.#.#.#.#.#.',
         '.#.#.#.#.#.',
         '.#.......#.',
         '.#.#.#.#.#.',
         '.#.#.#.#.#.',
         '###########']
    return {'o': o, 'p': parts, 'v': 165, 'g': g}
