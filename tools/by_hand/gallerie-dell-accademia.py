"""Gallerie dell'Accademia, Venice: the former church of Santa Maria della Carita (Bartolomeo Bon, 1441 to 1452), the
Scuola Grande di Santa Maria della Carita beside it (front by Giorgio Massari and Bernardino Maccaruzzi, about 1760,
finished 1830), and the convent of the Canonici Lateranensi behind them (Andrea Palladio from 1561, left unfinished,
partly rebuilt in 1834); turned into the Accademia's galleries by Giannantonio Selva and Francesco Lazzari from 1807,
with Carlo Scarpa's rooms of 1944 to 1949. It stands on Campo della Carita, at the south foot of the Accademia bridge.

tools/by_hand/mapped/ has no file. The outline is OpenStreetMap's: the multipolygon round the Scuola and the convent
(relation 2080489: outer way 138842906 and three courts, the small one behind the Scuola, a light well by the apse and
the large convent court) and the church (way 138842956, "ex Chiesa di Santa Maria della Carita"), written out below.
They agree with Esri aerial imagery: the church's long tiled roof on the campo side, the court behind the Scuola, the
large court in deep shadow, the skylit gallery range on the south-west side.

Sources: the outline from OpenStreetMap; Esri aerial imagery; photographs on Wikimedia Commons ("Chiesa di Santa
Maria della Carita e Accademia Venezia", from the Grand Canal: the church's brick front under three pointed gables,
its flank on the campo, the low pink Gothic stretch and Massari's white front set back beside it; "Accademia
(Venice)", the white front square on: four giant columns on a podium, an attic above the cornice). No heights are
published; all are estimated from those photographs: the church's eaves at 19.5 m and its ridge at 25.5 m, the
middle gable of its front at 26 m; the white front's cornice at 17 m and attic at 20 m; the convent ranges at 15 m
with tiled roofs 4 m high. The church's bell tower fell in 1744 and is not drawn.

`along` runs east-south-east (bearing 121) along the church and the convent's long south-west range; `out` runs
south-south-west, away from the campo and the Grand Canal. The church lies between along 10 and 54, out -21 and -1,
its front at along 10; the white front of the Scuola faces the campo at out -7, between along -10 and 4.
"""

# OpenStreetMap relation 2080489 (outer way 138842906 and its three courts) and way 138842956, the church; [lon, lat].
COMPLEX = [[12.3276105, 45.4308181], [12.3276981, 45.4309307], [12.3276385, 45.4309556], [12.3276868, 45.4310131], [12.3277619, 45.4311025], [12.3277457, 45.431109], [12.3277795, 45.4311627], [12.3277761, 45.4311642], [12.3278178, 45.4312197], [12.3280213, 45.4314717], [12.328016, 45.4314752], [12.3280217, 45.4314824], [12.3280247, 45.4314812], [12.3280285, 45.4314843], [12.328036, 45.4314807], [12.3280814, 45.431457], [12.3280793, 45.4314547], [12.3280829, 45.4314522], [12.3280802, 45.4314498], [12.3280882, 45.4314454], [12.3280875, 45.4314434], [12.3281015, 45.431436], [12.3281115, 45.4314307], [12.3281127, 45.4314321], [12.3281193, 45.4314287], [12.3281217, 45.4314311], [12.3281252, 45.4314298], [12.328128, 45.4314329], [12.3281811, 45.4314046], [12.3281767, 45.4314013], [12.328179, 45.4314], [12.3281728, 45.4313927], [12.3282304, 45.4313623], [12.3282093, 45.4313402], [12.3285695, 45.4311743], [12.3285738, 45.4311793], [12.3286684, 45.431141], [12.3286875, 45.431132], [12.3285626, 45.430974], [12.3283326, 45.4306856], [12.3282345, 45.4305642], [12.3276323, 45.4308127], [12.3276302, 45.4308107], [12.3276105, 45.4308181]]
COURT_SCUOLA = [[12.3281071, 45.4313341], [12.3281231, 45.4313245], [12.3282372, 45.4312717], [12.3281052, 45.4311011], [12.3279652, 45.4311568], [12.3280946, 45.4313155], [12.3281071, 45.4313341]]
COURT_SMALL = [[12.3283238, 45.4311658], [12.3283734, 45.4312259], [12.3285101, 45.4311661], [12.3284591, 45.4311071], [12.3283238, 45.4311658]]
COURT_LARGE = [[12.3282281, 45.4311142], [12.3284488, 45.4310215], [12.3284415, 45.4310133], [12.3284364, 45.431015], [12.3284309, 45.4310081], [12.3284356, 45.4310055], [12.3284148, 45.4309805], [12.3284097, 45.4309822], [12.3284049, 45.4309758], [12.3284092, 45.4309741], [12.3283887, 45.4309474], [12.3283828, 45.4309496], [12.328378, 45.4309432], [12.3283832, 45.4309415], [12.3283626, 45.4309138], [12.3283572, 45.4309159], [12.3283531, 45.4309108], [12.3283575, 45.4309087], [12.3283356, 45.4308807], [12.3283309, 45.4308829], [12.3283268, 45.4308769], [12.3283314, 45.4308753], [12.328309, 45.4308471], [12.3283044, 45.4308492], [12.328299, 45.4308424], [12.328304, 45.4308397], [12.3282829, 45.430814], [12.3282777, 45.4308161], [12.3282723, 45.4308089], [12.3282768, 45.4308071], [12.3282547, 45.4307794], [12.3282502, 45.4307811], [12.3282453, 45.4307746], [12.3282493, 45.4307725], [12.3282273, 45.4307446], [12.3282227, 45.4307462], [12.3282173, 45.4307398], [12.3282217, 45.4307386], [12.3282153, 45.4307296], [12.3282117, 45.4307248], [12.328069, 45.4307807], [12.3278362, 45.4308765], [12.3279615, 45.4310279], [12.3280294, 45.4310025], [12.3280483, 45.4310266], [12.3280576, 45.4310232], [12.3280682, 45.4310208], [12.3280669, 45.4310193], [12.3280609, 45.4310121], [12.3281277, 45.4309859], [12.3282281, 45.4311142]]
CHURCH = [[12.3282093, 45.4313402], [12.3282304, 45.4313623], [12.3282467, 45.4313779], [12.3282436, 45.4313798], [12.3282514, 45.4313878], [12.3282536, 45.4313865], [12.3283032, 45.4314405], [12.3282989, 45.4314421], [12.3283055, 45.4314495], [12.3283095, 45.4314479], [12.3283357, 45.4314757], [12.3283317, 45.4314775], [12.3283406, 45.4314875], [12.3283524, 45.4314817], [12.3283521, 45.4314805], [12.3284424, 45.4314392], [12.3284442, 45.431441], [12.3284483, 45.4314394], [12.3284468, 45.4314371], [12.3285219, 45.4314018], [12.328524, 45.4314045], [12.328529, 45.4314019], [12.3285272, 45.4313997], [12.3286141, 45.4313599], [12.3286152, 45.4313616], [12.3286202, 45.431359], [12.3286184, 45.4313572], [12.3287101, 45.4313146], [12.3287123, 45.4313165], [12.3287244, 45.4313104], [12.3287232, 45.4313085], [12.3287435, 45.4312994], [12.3287461, 45.4313013], [12.3287525, 45.4312973], [12.3287511, 45.431296], [12.328766, 45.4312886], [12.3287685, 45.4312905], [12.3287747, 45.4312868], [12.3287826, 45.4312649], [12.3287663, 45.4312442], [12.3287501, 45.431212], [12.3287278, 45.4311838], [12.3287094, 45.4311602], [12.3286875, 45.431132], [12.3286682, 45.4311413], [12.3285738, 45.4311793], [12.3285695, 45.4311743], [12.3282093, 45.4313402]]


def draw(h):
    s = h.site(121)
    part = h.part
    convent = [COMPLEX, COURT_SCUOLA, COURT_SMALL, COURT_LARGE]
    p = [[convent, 0, 15.0, 0, '', None, 0]]

    def roof(a0, a1, o0, o1, base=15.0, top=19.0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, top - base, 'gabled'))
    # The Scuola's hall behind the white front, a little higher than the convent.
    p.append(part(s.box(-10, 3, -7, 25), 0, 21.0, 4.0, 'gabled'))
    # The convent ranges: north-west on the rio terà, south-west (the skylit galleries), south-east, and the ranges
    # between the three courts.
    roof(-9, 3, 25, 58)
    roof(0, 56, 57, 72)
    roof(44, 55, -1, 57)
    roof(16, 27, -1, 19)
    roof(27, 44, 10, 19)
    roof(3, 24, 25, 35)
    roof(3, 11, 35, 57)
    roof(3, 16, -1, 3)
    # Massari's white front: podium, giant order and cornice, with the attic above.
    p.append(part(s.box(-10, 4, -8.5, -7), 0, 17.0))
    p.append(part(s.box(-8, 2, -8.5, -7.5), 17.0, 20.0))
    # The church: one nave under a long gabled roof, its rounded apse corners kept from the mapped outline.
    p.append(part(CHURCH, 0, 19.5))
    p.append(part(s.box(11.5, 53, -21, -1), 19.5, 25.5, 6.0, 'gabled'))
    # Its brick front, rising above the roof in three pointed gables, the middle one tallest.
    p.append(part(s.box(10, 11.5, -21, -1), 0, 19.5))
    p.append(part(s.box(10, 11.5, -15, -7), 19.5, 26.0, 6.5, 'gabled'))
    p.append(part(s.box(10, 11.5, -21, -15), 19.5, 22.5, 3.0, 'gabled'))
    p.append(part(s.box(10, 11.5, -7, -1), 19.5, 22.5, 3.0, 'gabled'))
    # Its mark: the church's front under its gables, and Massari's white columned front beside it.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '#####.#####',
            '#.#.#.#####',
            '#####.#.#.#',
            '#.#.#.#.#.#',
            '#####.#.#.#',
            '##.##.#.#.#',
            '##.##.##.##',
            '###########']
    # Seen from the Grand Canal by the bridge, looking south-south-east at the church front and the white front.
    return {'o': [COMPLEX, COURT_SCUOLA, COURT_SMALL, COURT_LARGE, CHURCH], 'p': p, 'v': 165, 'g': mark}
