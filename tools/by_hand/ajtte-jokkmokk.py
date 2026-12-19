"""Ájtte, Swedish Mountain and Sámi Museum, Kyrkogatan 3, Jokkmokk (opened June 1989; no architect named in the
sources found).

A low group of white rendered blocks and dark timber halls among pines. On the south side, which faces the road, the
entrance sits back between two wings under a flat canopy. Behind it, white blocks step up to the tallest, which
carries the museum's banner. Behind those stand a timber exhibition hall with a low gabled metal roof, running east to
west, and on the east a white block whose roof steps up in clerestory tiers. On the west a long wing with a dark
gabled roof runs north, and a low white wing joins it to the entrance.

Sources: OpenStreetMap way 297747530 "Ajtte Museum" (one outline, square corners, no parts or heights), which matches
the Esri World Imagery aerial to about 2 m. The outline here is that way. The divisions inside it are read from the
aerial: the hall's ridge and north lean-to, the clerestory bands, the shadow north of the banner block, and the west
wing's ridge. Photographs seen, all Wikimedia Commons: "Ajtte entré" and "Ajtte exteriör 01" (the entrance from the
south; the second was taken on 28 Oct 2012 at 13:17 with low sun on the entrance front, which shows that the front
faces south-south-west), "Ajttemuseet" (the canopy and the stepped clerestories), and "Ájtte, Svenskt fjäll, Jokkmokk",
"Ájtte, Svenskt fjäll och museum" and "Ájtte, Svenskt fjäll- och samemuseum" (the timber hall from the northern
garden, and the entrance court). No dimensions are published. Plan sizes come from the mapped outline. Every height
is an estimate, scaled from the glazing in the photographs: the banner block at about 11.5 m, the block beside it at
8.5 m, the timber hall at about 10 m to the ridge, the low wings at about 5 m.

Frame: h.site(106) at the pin, which stands on the building: `along` runs east-south-east, along the entrance front;
`out` runs south-south-west, toward the road. The entrance front is at out = 25.7 to 35.9.
"""


def draw(h):
    s = h.site(106)
    part = h.part
    box = s.box
    p = []
    # The west wing: a long range with a dark low-pitched roof, running north; its north end is cut on the slant.
    p.append(part(box(-54.7, -33.2, -32.6, 5.0), 0, 8.0, 2.2, 'gabled'))
    p.append(part(s.ring([(-54.7, -27.6), (-53.7, -32.6), (-47.6, -32.6), (-45.5, -38.8), (-33.2, -35.3), (-33.2, -32.6)]), 0, 5.5))
    # The low white wing on the south-west, with a flat roof, which comes forward of the entrance; and the low link
    # behind it that joins the west wing to the hall.
    p.append(part(box(-54.6, -11.0, 13.0, 35.9), 0, 5.0))
    p.append(part(box(-54.6, -33.2, 5.0, 13.0), 0, 5.0))
    p.append(part(box(-33.2, -16.4, -8.5, 13.0), 0, 4.5))
    p.append(part(box(-16.4, -11.3, 9.0, 13.0), 0, 4.5))
    # The timber exhibition hall: a lean-to along its north side and the main hall under a low gabled roof.
    p.append(part(box(-21.2, 13.0, -24.5, -18.1), 0, 6.5))
    p.append(part(box(-21.4, 15.5, -18.1, -0.7), 0, 10.0, 2.6, 'gabled'))
    # Between the hall and the entrance blocks: a flat-roofed gallery floor.
    p.append(part(box(-16.4, 21.0, -0.7, 14.0), 0, 6.0))
    p.append(part(box(15.4, 16.5, -7.7, -0.7), 0, 6.0))
    # The entrance group: the foyer under the canopy, the block beside it, and the tall banner block.
    p.append(part(box(-11.0, -3.0, 14.0, 25.7), 0, 4.5))
    p.append(part(box(-3.0, 6.8, 14.0, 25.7), 0, 8.5))
    p.append(part(box(6.8, 24.6, 14.0, 29.6), 0, 11.5))
    # The flat canopy over the doors, on posts, from the white wing to the block beside the doors.
    p.append(part(box(-11.0, -2.0, 25.7, 31.0), 3.0, 3.7))
    for a in (-8.0, -4.5):
        p.append(part(box(a - 0.2, a + 0.2, 30.4, 30.8), 0, 3.0))
    # The timber hall on the south-east, with a low gabled metal roof.
    p.append(part(box(24.6, 45.0, 18.6, 35.8), 0, 7.5, 1.6, 'gabled'))
    # The east block: its roof steps up toward the south in clerestory tiers.
    for o0, o1, top in ((-3.0, 3.0, 5.0), (3.0, 9.5, 6.5), (9.5, 15.5, 8.0), (15.5, 18.6, 9.0)):
        p.append(part(box(21.0, 40.3, o0, o1), 0, top))
    p.append(part(box(16.4, 21.0, 0.3, 14.0), 0, 6.5))
    # Its low east end, stepped as the outline is.
    p.append(part(s.ring([(40.3, -3.0), (40.3, 0.7), (43.6, 0.7), (43.6, 4.1), (45.4, 4.2), (45.3, 8.2), (53.6, 8.2),
                          (53.6, 18.6), (40.3, 18.6)]), 0, 4.5))
    # The ground the building covers: OpenStreetMap way 297747530, in metres along and out.
    outline = [(-33.2, -32.6), (-33.2, 12.6), (-11.4, 13.0), (-11.3, 9.0), (-16.5, 8.9), (-16.4, -8.0), (-16.4, -8.5),
               (-21.4, -8.5), (-21.2, -24.5), (13.1, -24.2), (13.0, -18.1), (15.5, -18.1), (15.4, -7.7), (16.5, -7.7),
               (16.4, 0.3), (20.9, 0.4), (21.0, -3.2), (40.3, -3.0), (40.2, 0.7), (43.6, 0.7), (43.5, 4.1), (45.4, 4.2),
               (45.3, 8.2), (53.6, 8.2), (53.6, 18.6), (45.0, 18.6), (45.0, 35.8), (24.6, 35.8), (24.6, 29.6),
               (6.8, 29.6), (6.8, 25.6), (-11.0, 25.7), (-11.0, 35.8), (-54.6, 35.9), (-54.7, -27.6), (-53.7, -32.6),
               (-47.6, -32.6), (-45.5, -38.8), (-33.2, -35.3)]
    # Its mark: the entrance front, the low wing and canopy, the stepped white blocks, the timber hall's gable.
    mark = ['......##...',
            '......##...',
            '....####...',
            '....####...',
            '....####.#.',
            '##..####.##',
            '###########',
            '###########']
    # Seen from the entrance court on the south side: the camera looks north-north-east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 16, 'g': mark}
