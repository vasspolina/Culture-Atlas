"""Royal BC Museum, 675 Belleville Street, Victoria (British Columbia Provincial Museum and Archives, 1965 to 1968,
provincial Department of Public Works; Fannin Tower finished 1969; Glass Lobby and IMAX theatre 1997).

The museum is four buildings joined: the long Exhibition Building on the east, the thirteen-storey Fannin Tower on the
west, and between them the 1997 Glass Lobby (the entrance from Belleville Street) and the IMAX theatre behind it; the
one-storey BC Archives stands apart to the north-west, across a narrow passage. Sources: the WSP structural seismic
assessment for the province (March 2018), which publishes the plan sizes and storey heights; photographs on Wikimedia
Commons ("Exterior of Royal British Columbia Museum, Victoria, British Columbia 01.jpg", the entrance from the north;
"RBCM - Gebäude.jpg", the Exhibition Building from the north-east, Thunderbird Park to its left; "Royal BC Museum
(44673887932).jpg", the Archives' folded canopy in front of the Exhibition Building; "Royal Museum Front.jpg").
OpenStreetMap's outline and the rings of its parts are right and are kept (copied here); its heights are replaced.

Published (WSP): Exhibition Building 94 by 34 m, storeys of 7.5, 7.4 and 5.7 m, so the roof at 20.6 m, and a
clerestory 24 by 84 m and 2.3 m high on it; Glass Lobby 32 by 26 m, its vestibule roof at the Exhibition Building's
second floor (7.5 m) and its foyer roof at the third (14.9 m); the IMAX theatre's roof at about the lobby's; Fannin Tower
26 by 28 m, thirteen storeys (first 3.7 m, then 2.8 m each, so 37.3 m) and a penthouse; Archives 26 by 35 m, one storey
of 5.8 m. Estimated: the parapets, the setback of the arcaded ground floor and the ledge over it, the sloped skirt of the
clerestory (drawn as a step), the porch and the two duct shafts at the entrance, and the penthouse's size (to 42 m, OpenStreetMap's
height). `along` runs north up the Exhibition Building's long side (bearing 354.2), from its south-west corner; `out`
runs east, across it to the side on Thunderbird Park.
"""

# OpenStreetMap's rings, [lon, lat]: the museum's outline, the lobby's foyer and its front bay, the IMAX theatre, the
# Fannin Tower, and the Archives.
OUTLINE = [[-123.368625, 48.419634], [-123.368634, 48.419634], [-123.368612, 48.419486], [-123.368277, 48.419509],
           [-123.368287, 48.419572], [-123.368206, 48.419577], [-123.368174, 48.419369], [-123.367785, 48.419396],
           [-123.36777, 48.419294], [-123.367701, 48.419298], [-123.367697, 48.419273], [-123.367219, 48.419306],
           [-123.367352, 48.42017], [-123.367832, 48.420137], [-123.367814, 48.420023], [-123.367883, 48.420019],
           [-123.367868, 48.41992], [-123.368061, 48.419907], [-123.368052, 48.419837], [-123.368061, 48.419814],
           [-123.368087, 48.419797], [-123.368123, 48.41979], [-123.368122, 48.419784], [-123.368175, 48.419781],
           [-123.368174, 48.419773], [-123.368188, 48.419771], [-123.368209, 48.41976], [-123.368214, 48.41974],
           [-123.368636, 48.419712], [-123.368625, 48.419634]]
FOYER = [[-123.36775, 48.419693], [-123.368219, 48.419665], [-123.368225, 48.4197], [-123.368262, 48.419698],
         [-123.368268, 48.419737], [-123.368214, 48.41974], [-123.368209, 48.41976], [-123.368188, 48.419771],
         [-123.368174, 48.419773], [-123.368175, 48.419781], [-123.367914, 48.419797], [-123.367913, 48.419806],
         [-123.367902, 48.419815], [-123.36789, 48.419818], [-123.367896, 48.419853], [-123.367887, 48.419854],
         [-123.367888, 48.419862], [-123.367881, 48.419868], [-123.367864, 48.419873], [-123.367883, 48.420019],
         [-123.367814, 48.420023], [-123.36775, 48.419693]]
FRONT = [[-123.36787, 48.419919], [-123.368061, 48.419907], [-123.368052, 48.419852], [-123.368054, 48.419824],
         [-123.368073, 48.419803], [-123.368104, 48.419792], [-123.368123, 48.41979], [-123.368122, 48.419784],
         [-123.367914, 48.419797], [-123.367913, 48.419806], [-123.367902, 48.419815], [-123.36789, 48.419818],
         [-123.367896, 48.419853], [-123.367887, 48.419854], [-123.367888, 48.419862], [-123.367881, 48.419868],
         [-123.367864, 48.419873], [-123.36787, 48.419919]]
IMAX = [[-123.367785, 48.419396], [-123.367821, 48.419613], [-123.367949, 48.419628], [-123.368096, 48.419618],
        [-123.368208, 48.419591], [-123.368174, 48.419369], [-123.367785, 48.419396]]
FANNIN = [[-123.368219, 48.419665], [-123.368206, 48.419577], [-123.368287, 48.419572], [-123.368277, 48.419509],
          [-123.368565, 48.41949], [-123.368594, 48.41967], [-123.368501, 48.419676], [-123.368497, 48.419655],
          [-123.36832, 48.419666], [-123.368325, 48.419693], [-123.368225, 48.4197], [-123.368219, 48.419665]]
ARCHIVES = [[-123.36815, 48.420009], [-123.368147, 48.419996], [-123.368131, 48.419901], [-123.36812, 48.419838],
            [-123.368624, 48.419799], [-123.368669, 48.420057], [-123.368533, 48.420067], [-123.36826, 48.420088],
            [-123.368165, 48.420096], [-123.36815, 48.420009]]


def draw(h):
    part = h.part
    s = h.site(354.2, 48.419273, -123.367697)    # the Exhibition Building's south-west corner
    p = []
    # The Exhibition Building: the arcaded ground storey set back under a white ledge, the stone-clad box of the two
    # gallery floors with its cornice, and the clerestory along the middle of the roof.
    L, W = 96.7, 35.7
    p.append(part(s.box(1.2, L - 1.2, 1.2, W - 1.2), 0, 7.2))
    p.append(part(s.box(0, L, 0, W), 7.2, 8.0))
    p.append(part(s.box(0.5, L - 0.5, 0.5, W - 0.5), 8.0, 19.8))
    p.append(part(s.box(0, L, 0, W), 19.8, 20.6))
    p.append(part(s.box((L - 84) / 2, (L + 84) / 2, (W - 24) / 2, (W + 24) / 2), 20.6, 21.6))
    p.append(part(s.box((L - 82) / 2, (L + 82) / 2, (W - 22) / 2, (W + 22) / 2), 21.6, 22.9))
    # The Glass Lobby: the foyer to the third-floor line, its glazed front bay, the two duct shafts beside it and the
    # porch over the doors on Belleville Street.
    p.append(part(FOYER, 0, 14.9))
    p.append(part(FRONT, 0, 13.5))
    t = h.site(354.2)
    p.append(part(t.box(17.0, 21.5, -14.8, -11.8), 0, 16.0))
    p.append(part(t.box(17.0, 21.5, -3.0, 0.0), 0, 16.0))
    p.append(part(t.box(21.0, 25.0, -11.0, -3.0), 0, 6.5))
    # The IMAX theatre behind it, its roof at about the lobby's.
    p.append(part(IMAX, 0, 15.0))
    # The Fannin Tower: thirteen storeys and a parapet, and the penthouse on the roof.
    p.append(part(FANNIN, 0, 38.5))
    p.append(part(t.box(-19.0, -10.0, -45.0, -35.0), 38.5, 42.0))
    # The Archives, one storey under its folded canopy.
    p.append(part(ARCHIVES, 0, 7.0))
    # Its mark: the Exhibition Building on its arcade, the Fannin Tower standing behind to the right.
    mark = ['.......####',
            '.......#..#',
            '######.####',
            '#.##.#.#..#',
            '#.##.#.####',
            '#.##.#.#..#',
            '######.####',
            '#.#.#.#####',
            '###########']
    # Seen from Belleville Street, looking south-south-west across the Exhibition Building's north end to the
    # entrance and the tower.
    return {'o': [OUTLINE, ARCHIVES], 'p': p, 'v': 195, 'g': mark}
