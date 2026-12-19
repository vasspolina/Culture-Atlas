"""Bengal Foundation: its headquarters, Bengal Shilpalay (the former Bengal Gallery of Fine Arts, opened 2000),
House 42, Road 27 old / Road 16 new, Dhanmondi, Dhaka. Renovated and reopened in April 2019 as a non-commercial,
museum-like art space with two exhibition halls (Quamrul Hassan and Subir Choudhury halls); Bengal Boi's bookshop
and cafe on the ground floor and the front lawn, a second cafe on the "second floor" (UNB).

The record is an organisation; the building it runs from is drawn. Sources: OpenStreetMap (way 298806119, tagged
House 42, Road 16, with the Bengal Foundation / Bengal Cafe node at the pin and the Bengal Boi node beside it);
Google and Esri satellite images of the plot; interior photographs (The Daily Star, 8 April 2019 and later; Bengal
Institute, Bengal Stream exhibition, December 2022) showing halls of raw board-formed concrete under long clerestory
bands; a bdnews24 photograph (December 2024) looking down an outside stair onto the lawn cafe, past the board-formed
concrete front wall and the bookshop's glass doors. No photograph of the whole outside was found.

Published: nothing on size or height. From the satellite images: the block stands at the back of the 24 by 21.5 m
plot outline, about 22 m wide and 16.5 m deep, behind a front lawn of trees; its flat roof carries three long
bands running with the street (drawn as low clerestory lanterns, as the interior photographs show). Estimated: three
storeys with tall halls, the roof at 13.5 m, parapet 14.3 m, lanterns 15 m. `along` runs west-southwest along the
Road 16 front from the plot's east corner; `out` runs north-northwest, away from the road.
"""


def draw(h):
    # The east corner of the OSM plot outline; its street side runs at a bearing of 240.
    s = h.site(240, 23.7533431, 90.3700446)
    part = h.part
    a0, a1, o0, o1 = 1.0, 23.0, 5.0, 21.5
    roof, top, t = 13.5, 14.3, 0.4
    p = []
    # The gallery block.
    p.append(part(s.box(a0, a1, o0, o1), 0, roof))
    # Its parapet.
    for b in ((a0, a1, o0, o0 + t), (a0, a1, o1 - t, o1), (a0, a0 + t, o0, o1), (a1 - t, a1, o0, o1)):
        p.append(part(s.box(*b), roof, top))
    # The three clerestory bands across the roof, running with the street.
    for o in (9.0, 12.5, 16.0):
        p.append(part(s.box(a0 + 1.0, a1 - 1.0, o, o + 1.5), roof, 15.0))
    o_ring = s.box(a0, a1, o0, o1)
    # Its mark: the low concrete block seen from the lawn, its roof lanterns showing above the parapet.
    mark = ['.##.###.##.',
            '###########',
            '#.........#',
            '#.##...##.#',
            '#.##...##.#',
            '#.........#',
            '###########']
    # Seen from Road 16: the front faces south-southeast, the camera looks north-northwest.
    return {'o': [o_ring], 'p': p, 'v': 330, 'g': mark}
