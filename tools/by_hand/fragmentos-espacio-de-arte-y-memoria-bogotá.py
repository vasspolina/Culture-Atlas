"""Fragmentos, Espacio de Arte y Memoria, Bogota: Carrera 7 No. 6B-30, La Candelaria.

Counter-monument by Doris Salcedo with Granada Garces Arquitectos (Carlos Granada), opened 2018 for the Ministry of
Culture, built among the ruins of a colonial house of the 16th century. It fills one long, narrow lot that runs
east-south-east from the east side of Carrera 7, between the Ministerio de Hacienda (Santa Barbara block; north and
east) and the Casa Cural of Santa Barbara (south). From the street: a walled forecourt (Patio Ruinas 1), then a comb
of low glass pavilions (Sala 1, Sala 2) joined by a corridor along the north wall, with two courts of ruined
rammed-earth walls between them (Patios Ruinas 2 and 3), and at the back a taller block holding services, a
second-floor room and Sala 3. The roofs are thin flat steel roofs with shallow folds.

Sources: Granada Garces Arquitectos' drawings published by ArchDaily (site plan, ground- and first-floor plans,
longitudinal sections A-A and B-B, all with scale bars) and its photographs of the salas and ruin courts; ArchDaily
gives 840 m2. Plan positions are measured from the ground-floor plan at its scale bar: lot about 69 by 18 m, low
pavilions 7.4 m wide across 11.8 m, corridor 2.7 m wide, back block 21 m by 14.5 m. Heights are measured from the
sections at their scale bars, not published: low roofs about 5.5 m over the floors, back block about 9.5 m, ruin walls
up to about 5 m, street wall about 3.5 m. The ground rises about 2 m from the street to the back; that is left out.
The lot's place is OpenStreetMap's: the Ministerio de Hacienda - Santa Barbara way (763264059) leaves exactly this
gap, its south edge 72 m long at bearing 119.4 from the Carrera 7 frontage.

Frame: origin at the lot's north corner on Carrera 7 (4.592821, -74.078389); `along` runs into the block,
east-south-east (bearing 120), `out` runs south-south-west across the lot (0 at the Hacienda wall, 18 at the
Casa Cural).
"""


def draw(h):
    s = h.site(120, 4.592821, -74.078389)
    P = h.part
    LOW, HIGH = 5.5, 9.5

    parts = [
        # the back block: services and stair, the second-floor room, Sala 3
        P(s.box(43.5, 64.4, 2.2, 16.7), 0, HIGH),
        # corridor along the north wall, from Sala 1 to the back block
        P(s.box(8.4, 43.5, 2.2, 4.9), 0, LOW),
        # Sala 1 and Sala 2, glass pavilions
        P(s.box(8.4, 15.8, 4.9, 16.7), 0, LOW),
        P(s.box(27.1, 34.5, 4.9, 16.7), 0, LOW),
        # street wall of the forecourt, on Carrera 7
        P(s.box(0, 0.6, 0.5, 17.5), 0, 3.5),
        # ruin walls: forecourt (Patio 1)
        P(s.box(4.0, 6.4, 3.3, 4.0), 0, 3.5),
        P(s.box(5.6, 6.4, 3.3, 7.8), 0, 3.5),
        P(s.box(5.6, 6.4, 9.1, 11.2), 0, 3.0),
        # old wall along the north boundary, forecourt and Patio 2
        P(s.box(0.7, 18.9, 0.7, 1.3), 0, 4.0),
        P(s.box(20.3, 25.3, 0.7, 1.3), 0, 4.0),
        # ruin walls: Patio 2
        P(s.box(17.0, 18.0, 5.8, 14.0), 0, 5.0),
        P(s.box(18.0, 19.8, 8.2, 8.9), 0, 4.0),
        P(s.box(20.5, 23.2, 8.2, 8.9), 0, 4.0),
        P(s.box(22.5, 23.8, 7.8, 17.2), 0, 5.0),
        P(s.box(22.4, 25.8, 5.4, 6.4), 0, 3.5),
        # ruin wall: Patio 3
        P(s.box(35.6, 37.0, 7.4, 17.0), 0, 4.0),
    ]
    return {
        'o': [s.box(0, 69, 0, 18)],
        'p': parts,
        'v': 120,     # from Carrera 7, looking into the block past the courts to the back block
        'g': [
            '...........',
            '...........',
            '...........',
            '......#####',
            '......#####',
            '#.###.#####',
            '#.###.#####',
            '#.#.#.#####',
            '#.#.#.#####',
            '###########',
        ],
    }
