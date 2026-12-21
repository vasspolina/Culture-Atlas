"""Latvian National Museum of Art, Jaņa Rozentāla laukums 1 (K. Valdemāra iela 10a), Riga (Wilhelm Neumann, 1903-05;
restored and extended by Processoffice with Andrius Skiezgelas, 2013-16).

A long neo-Baroque block on the north-west corner of the Esplanāde park: a raised centre with a high mansard roof and a
lantern, a four-column portico with a curved, sculpted gable on the front to K. Valdemāra iela (north-west), a rounded
apse on the park side (south-east), lower wings with low roofs, and end pavilions with mansard roofs and curved gables.
Sources: OpenStreetMap way 87971760 (name "Latvijas Nacionālais Mākslas muzejs"), whose outline is used as it is
(about 82 m by 21 m, the apse reaching 15 m out from the middle of the long axis); Wikimedia Commons photographs "The main
entrance of the Latvian National Museum of Art.jpg" (front, frontal) and "Latvijas Nacionālais mākslas muzejs (LNMM).jpg"
(park side with the apse and the north-east pavilion); the museum's page on the reconstruction (two underground levels,
3545 m², on the park side, not drawn because nothing of them stands above the square; the attic and cupola opened to
visitors). No heights are published: all are estimated from the frontal photograph against the portico (about 17 m
wide): cornice about 15 m, portico entablature 17.3 m, its gable 22 m, centre roof 22.5 m, lantern top about 26 m. The
small glazed box on the roof behind the south-west half of the centre is seen in the front photograph; its size and
place are estimates.
`along` runs from the south-west end (-41) to the north-east end on Elizabetes iela (+41), on bearing 40.5; `out` runs
from the front on K. Valdemāra iela (-10.5) to the park side (+10.5, the apse to +14.8).
"""
import math

# OpenStreetMap way 87971760, [lon, lat].
RING = [[24.1130569, 56.9556576], [24.1130639, 56.9556541], [24.1130763, 56.9556614], [24.1130888, 56.9556551],
        [24.1131008, 56.9556623], [24.1131111, 56.9556615], [24.1131217, 56.9556611], [24.1131219, 56.9556651],
        [24.1131457, 56.9556656], [24.1131685, 56.9556678], [24.113171, 56.9556636], [24.113187, 56.9556667],
        [24.1132027, 56.9556704], [24.1132177, 56.9556751], [24.113232, 56.9556805], [24.113241, 56.9556848],
        [24.1132496, 56.9556897], [24.1132577, 56.9556949], [24.1132649, 56.9557002], [24.1132738, 56.9557082],
        [24.1132812, 56.955717], [24.1132868, 56.9557259], [24.1132903, 56.9557352], [24.1132832, 56.9557355],
        [24.1132845, 56.9557485], [24.113284, 56.9557617], [24.1132911, 56.955762], [24.1132898, 56.9557675],
        [24.1132876, 56.9557731], [24.1133004, 56.9557807], [24.1132879, 56.955787], [24.1133008, 56.9557946],
        [24.1132939, 56.9557981], [24.1133246, 56.9558163], [24.1133315, 56.9558128], [24.1133633, 56.9558317],
        [24.1133556, 56.9558356], [24.1133873, 56.9558544], [24.113395, 56.9558505], [24.1134266, 56.9558693],
        [24.1134192, 56.955873], [24.1134507, 56.9558917], [24.1134581, 56.9558879], [24.11349, 56.9559069],
        [24.1134825, 56.9559106], [24.1135143, 56.9559295], [24.1135218, 56.9559257], [24.1135342, 56.9559331],
        [24.1135374, 56.9559315], [24.1135484, 56.9559381], [24.1135519, 56.9559363], [24.1135778, 56.9559517],
        [24.1135712, 56.955955], [24.1136032, 56.955974], [24.1136098, 56.9559707], [24.1136356, 56.9559859],
        [24.1136322, 56.9559876], [24.1136434, 56.9559942], [24.1136146, 56.9560087], [24.1136094, 56.9560056],
        [24.1135699, 56.9560254], [24.1135759, 56.956029], [24.1135476, 56.9560432], [24.1135438, 56.956041],
        [24.1135384, 56.9560437], [24.1135045, 56.9560607], [24.1135087, 56.9560631], [24.1134804, 56.9560773],
        [24.1134738, 56.9560734], [24.1134336, 56.9560935], [24.1134389, 56.9560967], [24.1134118, 56.9561103],
        [24.1134012, 56.9561041], [24.1133962, 56.9561066], [24.1133695, 56.9560907], [24.1133764, 56.9560872],
        [24.1133451, 56.9560687], [24.1133384, 56.956072], [24.1133116, 56.9560562], [24.1133165, 56.9560538],
        [24.1133057, 56.9560474], [24.113309, 56.9560457], [24.113297, 56.9560387], [24.1133027, 56.9560358],
        [24.1132711, 56.9560171], [24.1132655, 56.9560199], [24.113233, 56.9560007], [24.1132392, 56.9559976],
        [24.1132088, 56.9559795], [24.1132026, 56.9559826], [24.1131704, 56.9559635], [24.1131772, 56.9559601],
        [24.1131463, 56.9559418], [24.1131395, 56.9559452], [24.113107, 56.9559259], [24.1131138, 56.9559225],
        [24.1130834, 56.9559045], [24.1130766, 56.9559079], [24.1130642, 56.9559005], [24.1130523, 56.9559065],
        [24.1130387, 56.9558984], [24.1129458, 56.9558433], [24.1128527, 56.9557881], [24.1128392, 56.9557801],
        [24.1128519, 56.9557737], [24.1128398, 56.9557665], [24.1128465, 56.9557632], [24.1128157, 56.9557449],
        [24.112809, 56.9557483], [24.1127767, 56.9557291], [24.1127829, 56.955726], [24.1127509, 56.955707],
        [24.1127447, 56.9557101], [24.1127127, 56.9556911], [24.1127189, 56.9556881], [24.1126874, 56.9556694],
        [24.1126813, 56.9556725], [24.1126495, 56.9556536], [24.1126562, 56.9556502], [24.1126255, 56.955632],
        [24.1126188, 56.9556354], [24.1126066, 56.9556282], [24.1126037, 56.9556296], [24.1125924, 56.9556229],
        [24.1125877, 56.9556253], [24.1125609, 56.9556093], [24.1125655, 56.955607], [24.1125348, 56.9555888],
        [24.1125297, 56.9555914], [24.1125018, 56.9555749], [24.1125059, 56.9555728], [24.1124951, 56.9555664],
        [24.1125244, 56.9555517], [24.1125297, 56.9555549], [24.1125691, 56.9555351], [24.1125638, 56.955532],
        [24.1125921, 56.9555178], [24.1125956, 56.9555199], [24.1126345, 56.9555004], [24.112631, 56.9554983],
        [24.1126598, 56.9554839], [24.1126647, 56.9554868], [24.1127046, 56.9554669], [24.1126996, 56.9554639],
        [24.1127267, 56.9554503], [24.1127374, 56.9554567], [24.1127408, 56.955455], [24.1127675, 56.9554709],
        [24.1127619, 56.9554737], [24.1127935, 56.9554925], [24.1127992, 56.9554896], [24.1128254, 56.9555052],
        [24.1128219, 56.955507], [24.112833, 56.9555135], [24.1128298, 56.9555151], [24.112842, 56.9555224],
        [24.1128354, 56.9555257], [24.1128672, 56.9555445], [24.1128738, 56.9555412], [24.1129056, 56.9555601],
        [24.1128991, 56.9555634], [24.1129302, 56.9555819], [24.1129368, 56.9555786], [24.1129688, 56.9555976],
        [24.1129621, 56.955601], [24.1129938, 56.9556198], [24.1130005, 56.9556164], [24.1130321, 56.9556352],
        [24.1130251, 56.9556387], [24.1130569, 56.9556576]]


def draw(h):
    s = h.site(40.5)
    part = h.part
    p = []
    C = 15.2          # top of the main cornice
    # The long body under the main cornice, with the ledge of the cornice standing a little proud.
    p.append(part(s.box(-31, 31, -10.5, 10.5), 0, C - 0.6))
    p.append(part(s.box(-31.2, 31.2, -10.8, 10.8), C - 0.6, C))
    # The wings between the centre and the end pavilions: low hipped roofs.
    for a0, a1 in ((-31, -9), (9, 31)):
        p.append(part(s.box(a0, a1, -10.5, 10.5), C, 18.6, 3.4, 'hipped'))
    # The end pavilions, standing a little proud, with mansard roofs and a curved gable on each outer face.
    for sgn in (-1, 1):
        a0, a1 = sorted((sgn * 31, sgn * 41.2))
        p.append(part(s.box(a0, a1, -11.1, 11.1), 0, C))
        p.append(part(s.box(a0, a1, -11.1, 11.1), C, 20.8, 5.6, 'mansard'))
        e = a1 if sgn > 0 else a0
        p.append(part(s.box(e - 1.2, e + 1.2, -3.0, 3.0), C, 19.6, 2.2, 'round'))   # gable on the end face
        mid = (a0 + a1) / 2
        for o in (-11.1, 11.1):
            p.append(part(s.box(mid - 2.6, mid + 2.6, o - 1.2, o + 1.2), C, 19.4, 2.0, 'round'))
    # The raised centre: body to the cornice, a high mansard roof, a square lantern with its finial.
    p.append(part(s.box(-9, 9, -10.6, 10.6), 0, C))
    p.append(part(s.box(-9, 9, -10.6, 10.6), C, 22.6, 7.4, 'mansard'))
    p.append(part(s.box(-1.1, 1.1, -1.1, 1.1), 22.6, 24.8))
    p.append(part(s.box(-0.6, 0.6, -0.6, 0.6), 24.8, 26.2, 1.4, 'onion'))
    # The front portico on K. Valdemāra iela: four columns and an entablature, the curved sculpted gable over it.
    p.append(part(s.box(-8.6, 8.6, -11.6, -10.4), 0, 17.3))
    p.append(part(s.box(-7.4, 7.4, -11.4, -9.0), 17.3, 22.0, 4.7, 'round'))
    # The flight of steps up to the door.
    for i, (o0, top) in enumerate(((-17.0, 0.8), (-15.6, 1.6), (-14.2, 2.4))):
        p.append(part(s.box(-7.6 + i * 0.4, 7.6 - i * 0.4, o0, -11.6), 0, top))
    # The apse on the park side: a half-round to the cornice, its half-dome roof and the curved gable at its crown.
    ca, co, r = -0.2, 4.2, 10.6
    ang = [math.radians(22 + 136 * i / 24) for i in range(25)]
    apse = s.ring([(ca + r * math.cos(t), co + r * math.sin(t)) for t in ang])
    p.append(part(apse, 0, C))
    shrink = s.ring([(ca + (r - 1.2) * math.cos(t), co + (r - 1.2) * math.sin(t)) for t in ang] + [(ca, 8)])
    p.append(part(shrink, C, 19.0, 3.8, 'dome'))
    p.append(part(s.box(-2.6, 2.6, 13.2, 15.0), C, 19.8, 2.4, 'round'))
    # The small glazed box on the roof behind the south-west half of the centre.
    p.append(part(s.box(-14.5, -10.5, -2.0, 3.0), C, 19.8))
    # OpenStreetMap's outline.
    o = [RING]
    # Its mark: the front, the portico with its curved gable under the lantern.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...']
    # Seen from K. Valdemāra iela in front: the camera looks south-east.
    return {'o': o, 'p': p, 'v': 130, 'g': mark}
