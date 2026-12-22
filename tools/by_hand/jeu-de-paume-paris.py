"""Jeu de Paume, Paris (Melchior Viraut, 1861 to 1862, for Napoleon III's real-tennis courts; exhibition hall from 1909;
interior rebuilt by Antoine Stinco, 1991).

The pendant of the Orangerie (tools/by_hand/musee-de-l-orangerie.py) across the Tuileries: one long stone hall on the
Terrasse des Feuillants by the rue de Rivoli, arched windows between pilasters along both sides, a low hipped roof, and
towards the place de la Concorde the entrance front: a pediment over the whole width carried on two pairs of Ionic
columns on high plinths, round an arched door (photograph "Front of the Galerie nationale du Jeu de Paume", Wikimedia
Commons). French Wikipedia gives about 80 m by 13 m; OpenStreetMap's outline (assets/buildings/jeu-de-paume-paris.json)
agrees, 82 m by 12.5 m with the pilasters and the column pairs at the Concorde end, and gives one height, 13.8 m with a
4.2 m hipped roof. The outline is kept here; the hall stands to its cornice with the roof on it, and the two end
pediments, the column pairs and a small projection mid-way along the garden side (in the outline; its purpose is not
known) are added. No heights are published: cornice 9.6 m, pediment apex 12 m and ridge 13.8 m are estimated from the
photograph, scaled by the front's width, and agree with OpenStreetMap and with the Orangerie drawn alongside.
`along` runs west-north-west, from the east end (along -45) to the Concorde front (along +36); `out` runs
north-north-east, from the garden side (out -5.5) to the rue de Rivoli side (out +6.3).
"""
# OpenStreetMap's outline of the hall, [lon, lat], kept as it is.
OUTLINE = [
    (2.324544, 48.865601), (2.324534, 48.865604), (2.324533, 48.865609), (2.324475, 48.865626),
    (2.324477, 48.865628), (2.324428, 48.865645), (2.324426, 48.865642), (2.32442, 48.865644), (2.324422, 48.865647),
    (2.324372, 48.865664), (2.32437, 48.86566), (2.324366, 48.865665), (2.324316, 48.865681), (2.324314, 48.865679),
    (2.324308, 48.865681), (2.32431, 48.865684), (2.324261, 48.8657), (2.324259, 48.865697), (2.324206, 48.865717),
    (2.324204, 48.865715), (2.324196, 48.865717), (2.324198, 48.86572), (2.324149, 48.865736), (2.324142, 48.865733),
    (2.324132, 48.865736), (2.324136, 48.865741), (2.324011, 48.865783), (2.323999, 48.865768),
    (2.323971, 48.865777), (2.323982, 48.865791), (2.323956, 48.865796), (2.323951, 48.865797),
    (2.323953, 48.865801), (2.323905, 48.865817), (2.323903, 48.865813), (2.323895, 48.865816),
    (2.323898, 48.865819), (2.323848, 48.865836), (2.323846, 48.865832), (2.323838, 48.865835),
    (2.323841, 48.865837), (2.323792, 48.865854), (2.323789, 48.865851), (2.323783, 48.865853),
    (2.323785, 48.865856), (2.323738, 48.865872), (2.323735, 48.865868), (2.323727, 48.865871),
    (2.323729, 48.865874), (2.323681, 48.86589), (2.323679, 48.865887), (2.323671, 48.865889), (2.323674, 48.865892),
    (2.323625, 48.865908), (2.323623, 48.865906), (2.323616, 48.865908), (2.323618, 48.865911),
    (2.323569, 48.865927), (2.323562, 48.865924), (2.323551, 48.865927), (2.323562, 48.865941),
    (2.323546, 48.865946), (2.323559, 48.865964), (2.323575, 48.865958), (2.323606, 48.865998), (2.32359, 48.866004),
    (2.323603, 48.866022), (2.323619, 48.866016), (2.32363, 48.86603), (2.323638, 48.866027), (2.32364, 48.866022),
    (2.323688, 48.866006), (2.323691, 48.866009), (2.323698, 48.866007), (2.323695, 48.866003),
    (2.323744, 48.865987), (2.323746, 48.865991), (2.323754, 48.865988), (2.323752, 48.865985),
    (2.323799, 48.865969), (2.323802, 48.865972), (2.32381, 48.865969), (2.323808, 48.865966), (2.323855, 48.86595),
    (2.323858, 48.865954), (2.323866, 48.865951), (2.323864, 48.865948), (2.323911, 48.865933),
    (2.323914, 48.865936), (2.323921, 48.865933), (2.323919, 48.86593), (2.323967, 48.865914), (2.32397, 48.865918),
    (2.323977, 48.865915), (2.323975, 48.865912), (2.324023, 48.865896), (2.324025, 48.865899),
    (2.324043, 48.865893), (2.324041, 48.86589), (2.324201, 48.865838), (2.324203, 48.865841), (2.324222, 48.865835),
    (2.324219, 48.865831), (2.324267, 48.865815), (2.324269, 48.865818), (2.324276, 48.865816),
    (2.324274, 48.865813), (2.324323, 48.865797), (2.324326, 48.8658), (2.324379, 48.86578), (2.324381, 48.865782),
    (2.324388, 48.86578), (2.324386, 48.865777), (2.324435, 48.86576), (2.324437, 48.865763), (2.324444, 48.865761),
    (2.324442, 48.865758), (2.324491, 48.865741), (2.324493, 48.865745), (2.324603, 48.865705),
    (2.324611, 48.865708), (2.324619, 48.865705), (2.324599, 48.865672), (2.324568, 48.865634),
    (2.324571, 48.865633), (2.324544, 48.865601)]


def draw(h):
    outline = [[list(q) for q in OUTLINE]]
    s = h.site(296.64, 48.865830, 2.324031)
    part = h.part
    o0, o1 = -5.6, 6.3
    p = []
    # The hall: stone walls to the cornice and the low hipped roof over its whole length.
    p.append(part(s.box(-45.0, 36.2, o0, o1), 0, 13.8, 4.2, 'hipped'))
    # The pediments over each end front, standing before the roof's hips.
    for a0, a1 in ((-45.0, -42.2), (33.4, 36.2)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 12.0, 2.4, 'gabled'))
    # The two pairs of columns before the Concorde front, on their plinths, under the entablature.
    for c0, c1 in ((-4.4, -2.2), (2.7, 5.0)):
        p.append(part(s.box(36.2, 37.6, c0, c1), 0, 2.4))
        p.append(part(s.box(36.3, 37.5, c0 + 0.1, c1 - 0.1), 2.4, 8.6))
    # The steps before the entrance.
    p.append(part(s.box(36.2, 38.4, -2.2, 2.7), 0, 0.5))
    # The small projection mid-way along the garden side.
    p.append(part(s.box(-1.0, 1.3, -7.2, o0), 0, 4.0))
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
    # Seen from the south-west, from the Concorde end of the garden: the entrance front and the garden side.
    return {'o': outline, 'p': p, 'v': 70, 'g': mark}
