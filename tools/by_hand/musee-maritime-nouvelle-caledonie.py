"""Musee maritime de Nouvelle-Caledonie, 11 avenue James Cook, Noumea: the former harbour station on the quay, one steep
dark roof that comes down to the ground on white beams at its corners, with a flat porch to the sea side and the
mural-painted sheds of the 2010s extension to the east.

Sources: OpenStreetMap (way 1452468602, tagged as the maritime museum at number 11, with three building parts) for the
plan; Esri aerial for the roof; photographs from the museum's own site (museemaritime.nc), Nouvelle-Caledonie Tourisme
and Le Quotidien de l'Art, all showing the museum's name painted on the sheds beside the big roof.
Nothing is published. ESTIMATED from the photographs: the top of the roof, 14 m (the sea-side view: the porch stands
about 3.8 m against the vehicles parked beside it and the top is 3.7 times that; the face is 28 m wide in plan and the
roof rises at about 45 degrees over half of it); the porch 3.8 m; the sheds 3.5 m, the painted one rising to 6 m.
The roof is drawn as a pyramid over the mapped outline, its corners joined straight: the real one has a short ridge and a white gable under each face.
`along` runs east with the avenue (bearing 90); `out` runs south to the quay.
"""


def draw(h):
    s = h.site(90, -22.268137, 166.4339114)
    roof = [(-19.7, -17.0), (4.1, -17.2), (17.4, 2.3), (4.5, 13.0), (-18.3, 13.1), (-24.1, -3.1)]
    porch = s.box(-18.3, 2.0, 13.1, 16.4)      # mapped to -7.3; the photographs show it across most of the face
    low = [(13.8, -4.5), (25.9, -11.3), (31.0, -2.0), (25.2, 1.2), (23.0, -2.8), (19.5, -0.9), (21.0, 1.9), (17.4, 2.3)]
    painted = [(24.7, -13.6), (39.4, -13.7), (32.5, 0.4)]
    mural = h.part(s.ring(painted), 0, 6.0, 2.0, 'skillion')
    mural[5] = 250      # it falls towards the big roof
    P = [h.part(s.ring(roof), 0, 14.0, 13.5, 'pyramidal'), h.part(porch, 3.3, 3.8), h.part(s.ring(low), 0, 3.5), mural]
    o = s.ring([(-19.7, -17.0), (4.1, -17.2), (3.5, -15.1), (6.7, -8.6), (10.7, -10.7), (13.8, -4.5), (25.9, -11.3),
                (24.7, -13.6), (39.4, -13.7), (32.5, 0.4), (31.0, -2.0), (25.2, 1.2), (23.0, -2.8), (19.5, -0.9), (21.0, 1.9),
                (17.4, 2.3), (3.8, 9.4), (5.6, 12.9), (2.0, 13.1), (2.0, 16.4), (-18.3, 16.4), (-15.0, 9.8), (-21.6, -3.2),
                (-24.1, -3.1), (-17.2, -14.2)])
    return {'o': [o], 'p': P, 'v': 0, 'g': [
        '.....#.....',
        '....###....',
        '...#####...',
        '..#######..',
        '.#########.',
        '###########',
        '#.#######.#',
        '#.#.....#.#']}
