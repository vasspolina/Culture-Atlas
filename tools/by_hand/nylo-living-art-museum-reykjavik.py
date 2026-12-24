"""Nýló, the Living Art Museum (Nýlistasafnið), in Marshall House (Marshallhúsið), Grandagarður 20, Reykjavík: the
former Faxi herring factory on Grandi, built 1948 with Marshall Plan money, empty for decades, converted to galleries
and studios by Kurt og Pí (Ásmundur Hrafn Sturluson and Steinþór Kári Kárason) for HB Grandi and the city, opened
March 2017. Nýló shares it with Kling & Bang (kling-og-bang-reykjavik), Ólafur Elíasson's studio and a restaurant.
The museum's own site still gives Marshallhúsið, Grandagarður 20 as its address (checked 19 December 2026, a show
running to 17 December 2026).

The record's pin (64.145611, -21.919528) is not on the building: it lies about 1.5 km to the south-east, in the
Skúlagata area. Marshall House stands at 64.15613, -21.93898, and is drawn there. Its west corners are about 1,510 m
from the pin, so `--check` reports them as over 1500 m until the pin is moved.

Sources. OpenStreetMap way 106469883 (name Marshallhúsið, Grandagarður 20, 4 levels): a rectangle 37.7 m by 14.1 m
whose long side runs at bearing 55.8 degrees, kept as it is. Bing aerial imagery (zoom 18 and 19) shows the same white
roof, with a long shadow to the north-west and a grey line along its length (read here as the ridge of a low roof
behind the parapets), the oil tanks to the west and the open quay to the south-east. A 2016 photograph of the
south-east front (icenews.is, before the conversion): four storeys of large multi-pane factory windows in a white
rendered wall, with a loading door in the ground floor. A student model of the building (inspireli.com) shows a
long flat-topped front of four storeys with a gabled end wall. Published: built 1948, concrete frame, 1,839 m2 on
4.5 floors including the ground floor and a storage attic (inspireli.com entry), which fits the mapped footprint at
about 3.5 floors' worth of area. No height is published: 15 m to the eaves (ground floor about 4 m, three upper
floors about 3.6 m, from the man and the loading door in the photograph) and a 2 m rise to the ridge are estimates.

`along` runs north-east along the south-east front from its south corner (lat 64.1559834, lon -21.9392182); `out`
runs south-east, so the building lies at negative `out`, back from the quay.
"""


def draw(h):
    s = h.site(55.8, 64.1559834, -21.9392182)
    part = h.part
    L, W = 37.7, 14.15
    p = [
        # the four-storey factory block, a low gabled roof (the storage attic) behind the parapets
        part(s.box(0, L, -W, 0), 0, 17, 2, 'gabled'),
    ]
    o = s.box(0, L, -W, 0)
    mark = [
        '...........',
        '...........',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#...#.#',
        '#####...###',
    ]
    return {'o': [o], 'p': p, 'v': 326, 'g': mark}
