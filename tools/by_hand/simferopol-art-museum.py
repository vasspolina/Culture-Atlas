"""Simferopol Art Museum, the main building at Dolhorukivska 35: the former officers' assembly of the 51st Lithuanian
Infantry Regiment, built 1911-1913 (captions of the building drawings printed by the museum, almanac Staraya Yalta 2017).

Two storeys; two raised corner blocks with a recessed middle of five arched windows over the porch on the south-west
front, and a longer, slightly lower wing on the south-east side.

Sources: OpenStreetMap way 111790898 (outline, turned 38 degrees), an Esri aerial (hipped roofs), six photographs from
four sides, a photograph of 1913 and the small reproduction of the original roof plan and section.
Solved from the six photographs together, scaled by the outline (give or take 0.5 m): band between the storeys 4.8 m,
cornice of the corner blocks 11.5, their parapet 12.9, top of the wing's balustrade 11.6, so the wing's cornice 10.8.
Estimated: roof ridges 13.6 m (read off the small section), the north-west side and the rear, which no photograph shows,
and the depth of the far corner block (made equal to the near one). The curved gables on the parapets and the
balustrades are left out. The exhibition halls next door (way 98307167) are not drawn: no photograph of their outside.
along = north-east, out = south-east, from the pin of the drawing."""


def draw(h):
    s = h.site(38, 44.95729, 34.091488)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # the body: front range (its middle set back half a metre) and the rear, under two hipped roofs
    box(-27.7, -18, -16.7, 8.2, 0, 13.6, 2.8, 'hipped')
    box(-23, -1.9, -16.7, 8.4, 0, 13.6, 2.8, 'hipped')
    box(-10, 1, -16.7, -8.4, 0, 10.8)
    # raised corner blocks and their parapets on the two fronts
    for o0, o1 in ((-16.8, -9.7), (1.6, 8.7)):
        box(-28.2, -18, o0, o1, 0, 11.5)
        box(-28.2, -27.6, o0, o1, 11.5, 12.9)
    box(-27.6, -18, 8.1, 8.7, 11.5, 12.9)
    # porch on the front: balcony on four columns, two steps
    box(-29.9, -27.7, -7.4, -0.7, 4.3, 5)
    for a, o in ((-29.2, -5.6), (-29.2, -2.5), (-28.1, -6.2), (-28.1, -1.9)):
        p.append(h.part(s.circle(a, o, 0.32, 12), 0.2, 4.3))
    box(-29.7, -27.7, -6.8, -1.3, 0, 0.2)
    o = s.ring([(-28.2, 8.7), (-1.9, 8.7), (-1.9, -8.4), (1, -8.4), (1, -16.8), (-28.2, -16.8)])
    return {'o': [o], 'p': p, 'v': 10, 'g': [
        '.##.....##.',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '####...####',
        '#.##.#.##.#',
        '####.#.####']}
