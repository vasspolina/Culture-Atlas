"""FESPACO headquarters (siège du FESPACO), Ouagadougou: the festival's own office building, a project of 1989, occupied
in March 2005 and inaugurated on 27 December 2005; one floor above the ground (R+1) with 24 offices and a meeting room,
paid for by the Burkinabè state (LeFaso.net, "FESPACO : La fin du nomadisme"). No architect is named in the sources found.

The record is the festival; the building it stands for is this headquarters, in the fenced FESPACO compound
(OpenStreetMap way 30818292, name FESPACO, wikidata Q1202380) on the avenue by the Kadiogo bridge, opposite the CBC.
The compound holds two round buildings. The southwestern one (OpenStreetMap way 338758050, building=yes, untagged) is
taken to be the headquarters: a two-storey ring round a small courtyard, with a row of tilted plates on its east side.
The northern one (way 338758051, building=construction) is a tall roofless drum, taken to be the screening hall whose
works began in 1995 (same article) and is not drawn. Esri World Imagery (zoom 19) shows the southwestern ring about
36 m across with a courtyard about 14.5 m across, a small round drum on its west side, and the plates on its east.
Photographs on Wikimedia Commons ("Siege FESPACO Ouaga.jpg", "Siège du FESPACO 01.jpg", "Siege du Fespaco.jpg", the
last taken from the street gate) show the curved front: two storeys of window bands under a deep fascia, a raised band
carrying the letters FESPACO, and at the right-hand (northeast) end four tall plates, each a wall topped by a slope
that rises to the right and pierced by a round hole, the front one tallest, the others stepped back and lower. A guyed
lattice mast stands behind the building; it is left out.

No dimensions are published. Estimated: the ring's outer radius 17.8 m (OpenStreetMap's outline, which fits the imagery
within about 2 m), the courtyard's radius 7.2 m (imagery), the roof at 8.2 m and the lettered band at 9.0 m, the floor
bands (ground 4.2 m, balcony 4.2 to 5.1 m), and the plates 13.0, 12.2, 11.4 and 10.6 m high and 5 m long (from the
photographs, the storeys as scale). The plates' round holes are not drawn.

The pin lies in the middle of the compound, about 48 m east of the building's middle. `along` runs northeast and `out`
southeast (towards the avenue and the gate), from the middle of the ring.
"""
import math


def draw(h):
    s = h.site(45, 12.364235, -1.536217)
    part = h.part
    R, r = 17.8, 7.2
    p = []

    def ring(r_in, r_out, base, top):
        # an annulus as two half rings, so no polygon touches itself
        for d0 in (0, 180):
            p.append(part(s.arc(0, 0, r_in, r_out, d0, d0 + 180, 36), base, top))

    # The ring of offices: the ground floor, the projecting balcony slab, the set-back upper window band, the fascia.
    ring(r, R - 0.3, 0, 4.2)
    ring(r, R + 0.4, 4.2, 5.1)
    ring(r, R - 0.5, 5.1, 6.9)
    ring(r, R + 0.2, 6.9, 8.2)
    # The raised band that carries the letters, over the front facing the avenue.
    p.append(part(s.arc(0, 0, R - 2.5, R + 0.2, 85, 130, 12), 8.2, 9.0))
    # The small round drum on the west side.
    p.append(part(s.circle(-16.5, 3.3, 2.6, 16), 0, 8.2))
    # The four plates at the northeast end, facing the avenue: each a wall whose top climbs to the right (northeast),
    # the front one tallest; drawn in four steps each.
    for deg, top in ((47, 13.0), (35, 12.2), (23, 11.4), (11, 10.6)):
        a0 = 18.6 * math.cos(math.radians(deg)) - 2.5
        o0 = 18.6 * math.sin(math.radians(deg))
        low = 8.8
        for i in range(4):
            seg_top = low + (top - low) * (i + 1) / 4
            p.append(part(s.box(a0 + 1.25 * i, a0 + 1.25 * (i + 1), o0 - 0.4, o0 + 0.4), 0, round(seg_top, 2)))
    # The ground the building covers.
    o = s.circle(0, 0, R + 0.4, 36)
    # Its mark: the curved two-storey front with its window bands, the four plates rising at the right.
    mark = ['........#..',
            '.......##.#',
            '......###.#',
            '.....####.#',
            '######..###',
            '######.####',
            '#.#.#.#####',
            '###########',
            '#.#.#.##.##',
            '###########']
    # Seen from the street gate on the southeast: the camera looks northwest at the front and the plates.
    return {'o': [o], 'p': p, 'v': 315, 'g': mark}
