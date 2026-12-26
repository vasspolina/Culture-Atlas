"""Centro Cultural Recoleta, Buenos Aires: the old Recollect convent and asylum between the cemetery and the terraces, with
its red front on Junin, the row of courts, the neo-Gothic chapel (the El Aleph auditorium) and the water tower.

Position: OpenStreetMap's outline and courts, with the wings read off the Esri satellite view to about a metre. The names and
extent of the halls come from the centre's floor plan on Wikimedia Commons (Planta Centro Cultural Recoleta). Shapes are from
photographs there: the Junin front from several angles and one aerial view from the park to the north. No height is
published: they are estimates, from the storeys on Junin and from perspective in the aerial view (front 12 m with the pediment
at 14.5, chapel 16.5, tower 25, the Cronopios block 13 to 15). Heights count from Junin and the terraces; the
arcade below the terraces, the former shopping centre at the north-west end and the church of Pilar are left out.
`along` runs from the cemetery's far end to Junin (east-south-east), `out` towards the cemetery (south-south-west).
"""


def draw(h):
    s = h.site(108.6, -34.5863, -58.3926)
    p = []

    def flat(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # Junin: the entrance hall with its pediment, and the long wing to the north of it.
    flat(77.5, 89.6, -27.0, -1.0, 11.4)
    flat(77.5, 80.0, -24.0, -5.0, 12.2, 11.4)
    flat(88.4, 90.2, -20.0, -8.5, 12.0)
    for i in range(6):                            # the pediment, stepped
        flat(88.4, 90.2, -20.0 + i * 0.95, -8.5 - i * 0.95, 12.0 + (i + 1) * 0.42, 12.0 + i * 0.42)
    p.append(h.part(s.box(81.0, 91.0, -67.0, -27.0), 0, 10.6, 1.8, 'gabled'))
    p.append(h.part(s.box(90.2, 91.2, -28.0, -27.0), 0, 12.4))
    p.append(h.part(s.box(90.2, 91.2, -28.0, -27.0), 12.4, 14.0, 1.6, 'pyramidal'))
    # The long range of halls on the inner lane.
    p.append(h.part(s.box(45.0, 77.5, -7.5, 6.0), 0, 9.6, 2.4, 'gabled'))
    p.append(h.part(s.box(-3.0, 45.0, -8.5, 0.5), 0, 9.6, 2.4, 'gabled'))
    flat(-34.0, -3.0, -13.0, -4.5, 9.0)
    flat(-34.0, -3.0, -4.5, 1.0, 7.0)
    flat(-67.0, -34.0, -13.0, -5.0, 9.0)
    # The wings between the courts: Prometeus, then hall 4, with their red roofs.
    p.append(h.part(s.box(33.2, 45.0, 0.5, 25.0), 0, 10.0, 3.0, 'gabled'))
    p.append(h.part(s.box(-5.4, 6.4, 0.5, 25.0), 0, 10.0, 3.0, 'gabled'))
    flat(8.4, 17.0, 1.4, 9.4, 4.0)                # the pavilion in the fountain court
    # Round the court of the well: hall 5 along the cemetery, hall 6.
    flat(-26.0, -5.4, 16.5, 25.0, 7.0)
    flat(-34.0, -26.0, 1.0, 25.0, 8.0)
    # The Villa Villa hall, and the court of the tank with its tower.
    flat(-43.6, -34.0, -5.0, 22.0, 11.0)
    p.append(h.part(s.box(-67.0, -59.0, -5.0, 8.0), 0, 8.5, 2.2, 'gabled'))
    for a in (-72.0, -65.6):
        for o in (9.0, 15.6):
            flat(a, a + 1.4, o, o + 1.4, 20.0)
    for z in (7.0, 14.0):
        flat(-71.8, -64.4, 9.2, 16.8, z + 0.7, z)
    flat(-72.2, -64.0, 8.8, 17.2, 25.0, 20.0)
    # The chapel: a steep nave, the lower end towards the terrace, buttress turrets at the corners.
    p.append(h.part(s.box(8.0, 26.5, -46.0, -21.5), 0, 16.5, 6.0, 'gabled'))
    p.append(h.part(s.ring([(11.5, -46.0), (13.5, -51.0), (21.0, -51.0), (23.0, -46.0)]), 0, 11.5))
    for a, o in ((8.0, -46.0), (26.5, -46.0), (8.0, -21.5), (26.5, -21.5)):
        flat(a - 0.8, a + 0.8, o - 0.8, o + 0.8, 11.5)
        p.append(h.part(s.box(a - 0.8, a + 0.8, o - 0.8, o + 0.8), 11.5, 14.0, 2.5, 'pyramidal'))
    # The small mural block on the terrace.
    flat(-27.0, -11.5, -29.0, -20.0, 11.0)
    # The Cronopios block: two long side halls, the taller middle, the low end with cut corners towards the park.
    flat(38.0, 48.5, -46.5, -18.0, 13.0)
    flat(63.0, 74.0, -46.5, -18.0, 13.0)
    flat(48.5, 63.0, -44.0, -18.0, 11.5)
    flat(50.0, 60.0, -30.0, -20.0, 15.0, 11.5)
    p.append(h.part(s.ring([(38.0, -46.5), (47.5, -60.0), (62.0, -60.8), (74.5, -48.5), (74.0, -46.5)]), 0, 8.5))
    outline = [s.ring([(89.6, -1.0), (90.2, -27.0), (91.0, -67.0), (81.0, -67.0), (81.0, -27.0), (77.5, -27.0), (77.5, -7.5), (45.0, -7.5),
                       (45.0, -8.5), (-3.0, -8.5), (-3.0, -13.0), (-67.0, -13.0), (-72.2, 8.8), (-72.2, 25.0), (60.0, 25.0), (60.0, 6.0), (77.5, 6.0), (77.5, -1.0)]),
               s.ring([(8.0, -21.5), (26.5, -21.5), (26.5, -46.0), (21.0, -51.0), (13.5, -51.0), (8.0, -46.0)]),
               s.ring([(38.0, -18.0), (74.0, -18.0), (74.5, -48.5), (62.0, -60.8), (47.5, -60.0), (38.0, -46.5)]),
               s.box(-27.0, -11.5, -29.0, -20.0)]
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '##.##.##.##',
            '##.##.##.##']
    # Seen from the square on Junin: the pediment, the long wing running off to the right.
    return {'o': outline, 'p': p, 'v': 270, 'g': mark}
