"""Seoul Museum of Art, Seosomun main building, 61 Deoksugung-gil, Seoul: the former Gyeongseong Court (1928; Building
Division of the Government-General, Iwai Chosaburo with Sasa Keiichi and Iwatsuki Yoshiyuki), later the Supreme Court
(to 1995). For the museum (reopened 2002, Samoo Architects) only the front wall and the entrance porch were kept,
and a new building of three storeys and two basements was built behind them. The front was registered as cultural
heritage no. 237 in 2006. A rebuilding of the galleries is planned for 2029-30 and has not begun, so the
present building is drawn.

Sources: the Encyclopedia of Korean Culture ("서울 구 대법원청사"), the National Archives page on the Gyeongseong
court building (front facing north onto Deoksugung-gil), the English Wikipedia article, and photographs on Wikimedia
Commons: "Seoul Museum of Art (2014).jpg" (straight on from the forecourt), "Seoul Museum of Art (SeMA).jpg" (from the
north-east, at the forecourt stair), "Seoul Museum of Art-1.jpg" and "KSH Jeongdong (46).JPG" (2011, from the north).
Esri aerial imagery, too dark and leaning to show the roof in detail, confirms the block's place.
Published: the front wall is 60 m wide and 15.1 to 16.1 m high; the porch is 14.6 m wide, 8.7 m deep, 5 m high; there
are three storeys. Heights follow the published figures: the wings' cornice at 15.1 m, the central bay, set 1.1 m forward with its four
arched windows, to 16.1 m, the porch to 5 m; the new building's grey parapet, seen just above the wings' cornice and
set back 7 m behind the old front, is estimated at 15.8 m; the low rear entrance on
the south to 5 m; the porch's piers and arch spring, the cornices and pilasters from the straight-on photograph.

The footprint is OpenStreetMap's way 626112515 (61 m by 41.5 m, with the porch on the north and the rear entrance on
the south), which matches the published width. `along` runs east along the front; `out` runs south, away from it.
The pin, on the building, is the origin. The front wall stands at out = -13.25, the porch reaches out = -20.7.
"""


def draw(h):
    s = h.site(87.9, 37.56416, 126.973808)
    part = h.part
    box = s.box
    p = []
    # The kept front range: brick wings of three storeys on a granite base, under a projecting cornice, 61 m wide.
    p.append(part(box(-30.6, 30.6, -13.25, -6.0), 0, 14.3))
    p.append(part(box(-30.8, 30.8, -13.75, -6.0), 14.3, 15.1))
    p.append(part(box(-30.8, 30.8, -13.75, -6.0), 0, 1.2))
    # The central bay, set a little forward between two flat pilasters, rising above the wings to its own cornice.
    p.append(part(box(-9.6, 8.2, -14.4, -6.0), 0, 15.3))
    for a0, a1 in ((-9.6, -7.6), (6.2, 8.2)):
        p.append(part(box(a0, a1, -14.9, -14.4), 1.2, 15.3))
    p.append(part(box(-9.9, 8.5, -15.0, -6.0), 15.3, 16.1))
    # The granite porch: four piers carrying three arches on the front, a side arch each way, and the block above.
    for a0, a1 in ((-8.0, -6.6), (-3.2, -2.2), (1.4, 2.4), (5.2, 6.6)):
        p.append(part(box(a0, a1, -20.7, -19.3), 0, 4.0))
    for a0, a1 in ((-8.0, -6.6), (5.2, 6.6)):
        p.append(part(box(a0, a1, -15.9, -14.4), 0, 4.0))
    p.append(part(box(-8.0, 6.6, -20.7, -14.4), 4.0, 4.6))
    p.append(part(box(-8.2, 6.8, -20.9, -14.4), 4.6, 5.0))
    # The 2002 building behind the old front: its grey parapet shows just above the wings' cornice.
    p.append(part(box(-30.6, 30.6, -6.0, 28.2), 0, 15.8))
    # The low rear entrance on the south side.
    p.append(part(box(-7.8, 8.5, 28.2, 32.2), 0, 5.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[126.9734555, 37.5642685], [126.9734731, 37.5638957], [126.9737317, 37.5639033], [126.9737333, 37.5638687],
         [126.9739173, 37.5638742], [126.9739156, 37.563911], [126.9741663, 37.5639184], [126.9741489, 37.5642894],
         [126.9738955, 37.5642819], [126.9738924, 37.5643484], [126.9736911, 37.5643424], [126.9736942, 37.5642756],
         [126.9734555, 37.5642685]]
    # Its mark: the front from the forecourt, the raised central bay with its arched windows over the three-arched porch.
    mark = ['...#####...',
            '####.#.####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '###.#.#.###']
    # Seen from the forecourt to the north, as in the photographs: the camera looks south at the front.
    return {'o': [o], 'p': p, 'v': 178, 'g': mark}
