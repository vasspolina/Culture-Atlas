"""Cite de l'architecture et du patrimoine, Paris: the Paris wing of the Palais de Chaillot (Jacques Carlu, Louis-
Hippolyte Boileau and Leon Azema, 1935 to 1937, on the curved wings of Davioud's Trocadero of 1878; the Cite opened
here in 2007 after the fire of 1997 and its rebuilding, the Theatre national de Chaillot below it under the parvis).

The palace is two matching wings either side of the parvis on the Place du Trocadero. The Passy (west) wing is drawn in
tools/by_hand/musee-de-l-homme.py; this file draws only the Paris (east) wing and uses that file's frame, the same
levels and the same middle line (out = -48, halfway across the 52 m parvis), so the two halves stand as mirror images
and do not overlap. OpenStreetMap outlines the wing well (the head pavilion with the colonnade of its parvis front, the
curved gallery and the end pavilion near the Seine) but stands all of it at one height of 30 m, with two small gabled
roof pieces on the head pavilion that no photograph shows; they are left out. The outline is kept and the volumes are
set from the view from the Eiffel Tower ("Palais de Chaillot du Eiffel.jpg", Wikimedia Commons), where this wing, on
the right, repeats the Passy wing: the head pavilion with its attic, the long colonnade round the curve, the end
pavilion with a lower attic. Published: the curved wings, kept from the old Trocadero, are 195 m long; the palace is
given as about 30 m high. Estimated, as for the Passy wing: the head pavilion to its cornice 27 m, its attic 34 m, the
parvis portico 20 m, the curved gallery 21 m at the colonnade and 22.5 m behind it, the end pavilion 24 m with an
attic to 31 m. The ground falls towards the Seine; heights are from the foot of each part on the garden side.

`along` runs down the palace's axis from the Place du Trocadero towards the Eiffel Tower (south-east); `out` runs
south-west, so this wing lies at negative out: its parvis front at out = -74, the head pavilion's back at -108, and the
curved gallery swings out to the end pavilion at along 76 to 103.5, out -225 to -260.5. The pin stands on the gallery
where it leaves the head pavilion.
"""


def draw(h):
    s = h.site(133.5, 48.86205, 2.28765)        # the frame of the Passy wing (musee-de-l-homme.py)
    part = h.part
    # The ground the wing covers, as OpenStreetMap outlines it.
    ring = [
        (2.29079, 48.86323), (2.290693, 48.863276), (2.290576, 48.863317), (2.290467, 48.863344),
        (2.290354, 48.863363), (2.290223, 48.863373), (2.290111, 48.863371), (2.289934, 48.863354),
        (2.289824, 48.863335), (2.28971, 48.86331), (2.289561, 48.86327), (2.289453, 48.863236),
        (2.289245, 48.863155), (2.289126, 48.863098), (2.288872, 48.862967), (2.288698, 48.862864),
        (2.288633, 48.862906), (2.288638, 48.862923), (2.288631, 48.862938), (2.28861, 48.862954),
        (2.288595, 48.862958), (2.288555, 48.862956), (2.288546, 48.862962), (2.288478, 48.862915),
        (2.288423, 48.862954), (2.288383, 48.862927), (2.288369, 48.862936), (2.288176, 48.862805),
        (2.28819, 48.862796), (2.288154, 48.86277), (2.28821, 48.862734), (2.288141, 48.862687),
        (2.288224, 48.862635), (2.288207, 48.862625), (2.288219, 48.862616), (2.288236, 48.862628),
        (2.288274, 48.862603), (2.288257, 48.862592), (2.288271, 48.862583), (2.288289, 48.862594),
        (2.288327, 48.86257), (2.28831, 48.862557), (2.288323, 48.86255), (2.28834, 48.862561),
        (2.288381, 48.862535), (2.288363, 48.862524), (2.288376, 48.862517), (2.288393, 48.862528),
        (2.288433, 48.862502), (2.288416, 48.862491), (2.28843, 48.862482), (2.288446, 48.862494),
        (2.288485, 48.862467), (2.288469, 48.862456), (2.288483, 48.862447), (2.2885, 48.862458),
        (2.288537, 48.862433), (2.288522, 48.862423), (2.288533, 48.862415), (2.288549, 48.862426),
        (2.288579, 48.862407), (2.288646, 48.862454), (2.288705, 48.862417), (2.28874, 48.862441),
        (2.28876, 48.862428), (2.288783, 48.862443), (2.288782, 48.862471), (2.288789, 48.86249),
        (2.288822, 48.862522), (2.288847, 48.862534), (2.288874, 48.862542), (2.288903, 48.862546),
        (2.288933, 48.862546), (2.288954, 48.86256), (2.288934, 48.862573), (2.28897, 48.862598),
        (2.288915, 48.862633), (2.288976, 48.862677), (2.288968, 48.862682), (2.289059, 48.862737),
        (2.28926, 48.86285), (2.289463, 48.862945), (2.289638, 48.863011), (2.289817, 48.863066),
        (2.289879, 48.863082), (2.290008, 48.863104), (2.290107, 48.863115), (2.290243, 48.863114),
        (2.290329, 48.863104), (2.290411, 48.863085), (2.290541, 48.863031), (2.290622, 48.862987),
        (2.290708, 48.862925), (2.290716, 48.862931), (2.290738, 48.862917), (2.290808, 48.862966),
        (2.290854, 48.862936), (2.290898, 48.862966), (2.290907, 48.862961), (2.290991, 48.863017),
        (2.291068, 48.863069), (2.291059, 48.863075), (2.291102, 48.863105), (2.291056, 48.863134),
        (2.291065, 48.86314), (2.290901, 48.863246), (2.290892, 48.863241), (2.290847, 48.86327),
        (2.29079, 48.86323)
    ]
    o = [[list(p) for p in ring]]
    p = []
    # The head pavilion: the main block with its attic, the portico on the parvis with the pier at its north end, the
    # steps of its front on the Place du Trocadero, and the bay where the gallery joins.
    p.append(part(s.box(-28.3, 28.0, -107.5, -83.2), 0, 27.0))
    p.append(part(s.box(-19.5, 18.5, -106.0, -83.5), 27.0, 34.0))
    p.append(part(s.box(-22.7, 22.0, -83.2, -74.3), 0, 20.0))
    p.append(part(s.box(-28.4, -22.7, -83.2, -76.2), 0, 20.0))
    p.append(part(s.box(-29.9, -28.3, -107.8, -87.5), 0, 24.0))
    p.append(part(s.ring([(-28.3, -107.5), (28.1, -107.5), (28.1, -110.8), (22.4, -110.8), (22.4, -117.5),
                          (-22.3, -118.8), (-22.3, -111.6), (-28.2, -112.0)]), 0, 22.0))
    # The curved gallery, from the head pavilion to the end bay, its outer and inner edges as mapped: the colonnade on
    # the garden (inner) side, 5 m deep, under the cornice; behind it the gallery, its parapet a little higher.
    outer = [s.of(q) for q in ring[1:16]]           # from the end bay back to the head pavilion
    inner = [s.of(q) for q in ring[79:90]]          # from the head pavilion to the end bay
    ca, co = 116.5, -147.3                          # the middle of the inner edge's arc

    def back(a, o, d=5.0):
        r = ((a - ca) ** 2 + (o - co) ** 2) ** 0.5
        return (a + (a - ca) / r * d, o + (o - co) / r * d)
    mid = [back(a, o) for a, o in inner]
    p.append(part(s.ring(outer + mid), 0, 22.5))
    p.append(part(s.ring(mid + list(reversed(inner))), 0, 21.0))
    # The end bay of the gallery, as high as the end pavilion's cornice, and the end pavilion with its attic.
    p.append(part(s.ring([(67.7, -252.4), (76.4, -253.6), (76.4, -224.6), (67.4, -222.8)]), 0, 24.0))
    p.append(part(s.box(76.3, 103.5, -260.5, -224.8), 0, 24.0))
    p.append(part(s.box(81.5, 98.0, -254.0, -231.0), 24.0, 31.0))
    # Its mark: the head pavilion and its attic, the curved colonnade running from it (the Passy wing's, mirrored).
    mark = ['.###.......',
            '#####......',
            '###########',
            '##.##.#.#.#',
            '##.##.#.#.#',
            '##.##.#.#.#',
            '###########']
    # Seen from the Trocadero gardens: the camera looks north-north-west across them at the colonnade, the head
    # pavilion at left (the Passy wing's view, mirrored about the axis).
    return {'o': o, 'p': p, 'v': 342, 'g': mark}
