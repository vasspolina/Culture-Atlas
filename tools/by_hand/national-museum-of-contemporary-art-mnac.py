"""National Museum of Contemporary Art (MNAC), Bucharest: the museum occupies the west wing (wing E4) of the Palace of
the Parliament (Palatul Parlamentului, the former Casa Poporului), so what stands on the map is the palace.

No other space in the atlas carries the palace, so it is drawn here once, whole; a later space inside it (the Senate,
the Chamber of Deputies, the Museum of Romanian Folk Costume) should reuse this file the way musee-des-arts-decoratifs.py
reuses the Louvre's.

The palace: chief architect Anca Petrescu with a team of some 700, built 1984 to 1997 on Dealul Spirii at the west end
of Bulevardul Unirii; the main front faces east over Piata Constitutiei and down the boulevard. Published (Wikipedia):
plan 240 m by 270 m, 84 m above ground, 12 floors. OpenStreetMap maps it as one outline at 29 m with two strips at 58 m
and 86 m; the outline (corner pavilions on the diagonal, the west projection) is kept as mapped, and the two courtyards
it maps are left as roofs, since the parts here carry no holes. The tiers are estimated from a frontal photograph from
Piata Constitutiei (goodfreephotos.com, Panasonic GH3): a low front range of arcades with an attic storey (about 30 m),
a second tier set back with a raised pavilion at each end (about 46 and 54 m), and the central block, about 86 m across,
to 78 m with its end bays to 84 m (the published height). Behind it a core block holds the great halls (58 m,
as OpenStreetMap). Every tier height except the 84 m top is an estimate; the palace stands on a raised terrace, which
is not drawn.

Frame: h.site(0) at the palace's middle: `along` runs north, `out` runs east (towards the main front).
"""


# OpenStreetMap's outline of the palace (relation 2230391), [lon, lat]
OUTLINE = [
    [26.08625, 44.426934],
    [26.086236, 44.426729],
    [26.086044, 44.426592],
    [26.085886, 44.426598],
    [26.08587, 44.426348],
    [26.086224, 44.426336],
    [26.08623, 44.42642],
    [26.086432, 44.426555],
    [26.087131, 44.426528],
    [26.087126, 44.426461],
    [26.087552, 44.426447],
    [26.087557, 44.426505],
    [26.088176, 44.426482],
    [26.088373, 44.426338],
    [26.088358, 44.426209],
    [26.088726, 44.42619],
    [26.088749, 44.426442],
    [26.088617, 44.426449],
    [26.088416, 44.426617],
    [26.088486, 44.427456],
    [26.088548, 44.428273],
    [26.088782, 44.42843],
    [26.088925, 44.428425],
    [26.088948, 44.428674],
    [26.088606, 44.428688],
    [26.088592, 44.428557],
    [26.088307, 44.428388],
    [26.087516, 44.42842],
    [26.086658, 44.428461],
    [26.086429, 44.428654],
    [26.086444, 44.428772],
    [26.086086, 44.428793],
    [26.086053, 44.428533],
    [26.086209, 44.428525],
    [26.086438, 44.428325],
    [26.0864, 44.427853],
    [26.086029, 44.427867],
    [26.085991, 44.427296],
    [26.086283, 44.427283],
    [26.08625, 44.426934]]


def draw(h):
    s = h.site(0, 44.4275, 26.0874)
    part = h.part
    outline = OUTLINE

    def box(e0, e1, n0, n1):          # east-west, then north-south, in metres from the middle
        return s.box(n0, n1, e0, e1)

    p = [
        # the whole ground plan: front range, side and back wings around the courts
        part(outline, 0, 30),
        # the attic storey of the wings, set back from the cornice
        part(box(-76, 78, -96, 96), 30, 36),
        # second tier, set back from the east front
        part(box(-50, 72, -82, 82), 36, 46),
        part(box(48, 72, 58, 82), 46, 54),
        part(box(48, 72, -82, -58), 46, 54),
        # the core of great halls behind the central block
        part(box(-40, 20, -52, 52), 46, 58),
        # the central block facing the boulevard, its end bays and its crowning attic
        part(box(18, 66, -43, 43), 46, 78),
        part(box(18, 66, 27, 43), 78, 84),
        part(box(18, 66, -43, -27), 78, 84),
        part(box(18, 30, -27, 27), 78, 82),
        # the columned porch of the main entrance
        part(box(81, 90, -16, 16), 0, 22),
    ]
    g = [
        "...#####...",
        "...#####...",
        "...#####...",
        ".#########.",
        ".#########.",
        "###########",
        "###########",
        "#.#.#.#.#.#",
        "###########",
    ]
    return {'o': [outline], 'p': p, 'v': 270, 'g': g}
