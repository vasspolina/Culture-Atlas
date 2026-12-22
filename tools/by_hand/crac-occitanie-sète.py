"""Crac Occitanie, Sete (a fish-freezing warehouse on the Quai Aspirant Herber, converted by Lorenzo Piqueras, 1997).

A long, plain warehouse, two storeys high, running east from the quay along the rue Richelieu, under a row of shallow
trussed gables hidden behind a level parapet; at its west end, on the quay, the newer entrance and office block with a
broad concrete canopy carried on one tall pillar. Sources: the centre's architecture page (Piqueras's south elevation
and long section, the ground- and first-floor plans with room sizes, and facade photographs of 1993, 2007 and 2021),
and the OpenStreetMap (French cadastre) outline, way 135830605, with the canopy, way 135828219. Published: the room
sizes on the plans (salle 1 about 9.4 by 22 m, ceilings 6.85 m and 7 m), which give a hall about 46 m by 23 m and
match the cadastre outline (53 m with the entrance block, 24 m). Estimated from the elevation drawing, scaled by the
plan: parapet 8.2 m, roof trusses rising about 1 m in four bays of about 10.7 m, canopy at 7.6 to 8.6 m. The north
part of the west end is drawn as the cadastre has it (set back 6 m); the plans suggest the toilets reach further
west there, which is not drawn. `along` runs east from the quay along the rue Richelieu, `out` runs south; the origin
is the forecourt artwork mapped at 43.39896, 3.69812, on the building's west front.
"""


def draw(h):
    s = h.site(90, 43.39896, 3.69812)
    part = h.part

    def r(pts):          # points as (east, north) metres, as read from the mapped outline
        return s.ring([(x, -y) for x, y in pts])

    def box(x0, x1, y0, y1):
        return r([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

    hall = r([(2.3, 15.8), (2.3, 7.2), (-3.6, 7.6), (-3.6, -8.1), (45.5, -8.6), (45.5, -4.8), (49.4, -4.9),
              (49.0, 15.9), (19.5, 15.8)])
    canopy = r([(-3.6, -8.1), (-3.6, 7.6), (-5.7, 7.6), (-5.7, 9.9), (-9.5, 9.9), (-9.5, -8.0)])
    p = []
    # Entrance and office block on the quay: two storeys under a flat roof, to the parapet.
    p.append(part(r([(2.3, 15.8), (2.3, 7.2), (-3.6, 7.6), (-3.6, -8.1), (6.0, -8.2), (6.0, 15.8)]), 0, 8.2))
    # The warehouse hall: walls to the parapet, the trussed gables just showing above it, ridges running north-south.
    p.append(part(r([(6.0, -8.2), (45.5, -8.6), (45.5, -4.8), (49.4, -4.9), (49.0, 15.9), (6.0, 15.8)]), 0, 7.6))
    for i in range(4):
        x0 = 6.0 + i * 10.75
        p.append(part(box(x0, x0 + 10.75, -8.2, 15.8), 7.6, 8.4, 0.8, 'gabled'))
    # The parapet along the rue Richelieu front, level with the entrance block.
    p.append(part(box(6.0, 45.5, -8.5, -7.9), 7.6, 8.2))
    # The entrance canopy over the forecourt: a thick slab over the south part, a lower one to the north, one pillar.
    p.append(part(box(-9.5, -3.6, -8.0, 2.5), 7.4, 8.6))
    p.append(part(box(-9.5, -3.6, 2.5, 7.6), 5.4, 6.0))
    p.append(part(box(-8.6, -8.0, -1.8, -1.2), 0, 7.4))
    return {
        'o': [hall, canopy],
        'p': p,
        'v': 90,
        'g': [
            '...........',
            '...........',
            '###########',
            '###########',
            '.#.....#..#',
            '.#.....##.#',
            '.#.....#..#',
            '.#..####..#',
            '.#..#..#..#',
            '.#..#..#..#',
            '###########',
        ],
    }
