"""Halle Saint Pierre, Paris: a covered market hall of iron, glass and brick at the foot of the Butte Montmartre, now a
museum of outsider and naive art.

A long hall with a low roof falling to the streets, both ends rounded in facets, and a raised lantern along the middle.

Sources: the mapped outline (OpenStreetMap way 45073393), which the IGN aerial confirms; heights measured in the national
laser survey (IGN LiDAR HD, surface less ground); photographs of the rounded south end (structurae.net,
paris-promeneurs.com, culturetravel.com), of the rue Ronsard side and of the north end from the hill above.
Measured: side eaves 7.7 to 8.7 m, the roof 10.7 m where it meets the lantern, the lantern 13.7 m in the north and 14.9 m
in the south (the street falls southwards; drawn at 14.2 m), the eave of the north end 7.6 m and of the south end 9.2 m.
Estimated: the straight facets of the end roofs and the height of the lantern's sides. The low additions in the two
northern corners, the masts and the chimney are left out.

`along` runs across the hall, west to east (bearing 94); `out` runs south along it. The origin is the middle of the hall.
"""


def draw(h):
    s = h.site(94, 48.884843, 2.344524)
    south = [(13.7, 27.7), (12.6, 33.4), (8.5, 38.5), (3.4, 40.8), (-3.4, 40.8), (-8.5, 38.5), (-12.6, 33.4), (-13.7, 27.7)]
    north = [(-a, -o) for a, o in south]
    p = [h.part(s.box(-18.2, 18.2, -27.8, 27.8), 0, 11.8, 3.6, 'gabled')]
    # The rounded ends: whole facetted cones, their inner halves hidden in the hall.
    for end, eave in ((north, 7.7), (south, 9.1)):
        c = end[0][1]
        whole = end + [(-a, 2 * c - o) for a, o in end[1:-1]]
        p.append(h.part(s.ring(whole), 0, eave + 4.4, 4.4, 'pyramidal'))
    # The lantern, with its own rounded ends.
    p.append(h.part(s.box(-4.8, 4.8, -27.6, 28.6), 10.4, 14.2, 1.9, 'gabled'))
    for c in (-27.6, 28.6):
        p.append(h.part(s.circle(0, c, 4.8, 12), 10.4, 14.2, 1.9, 'pyramidal'))
    o = [s.ring([(-18.2, -27.8)] + north[::1] + [(18.2, -27.8), (18.2, 27.8)] + south + [(-18.2, 27.8)])]
    return {'o': o, 'p': p, 'v': 30, 'g': [
        '...#####...',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '###########']}
