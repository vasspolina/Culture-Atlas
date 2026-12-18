"""Parco Archeologico di Pompei: Porta Marina, the park's main entrance, with the Antiquarium on the terrace beside it.

The record is the whole archaeological park (the Roman city, 66 ha, and its outlying sites), which has no building of its
own. The building it is drawn as is the one its pin and address name: Porta Marina, the western gate of the Roman city
where visitors enter up the paved ramp of Via Marina. The pin (40.74851, 14.48309) sits on OpenStreetMap's node for the
gate (node 317723948, historic=city_gate, name Porta Marina, wikidata Q107305663) within about 1 m. Beside the gate, on
the terrace of the Temple of Venus, stands the Antiquarium, the park's museum (OpenStreetMap node 8362572570,
reopened in January 2021), drawn with it because it is the one roofed building at the entrance.

The gate: a vaulted passage through the city wall, dated to the Sullan colony (after 89 BC) by most sources, with two
openings in its west face, a low one for people on the left (north) and a tall one for animals and carts on the right
(south), seen from the west in photographs on pompeii.pictures ("Gate Marine", May 2011 and later views looking east
up the ramp). To its left rises the masonry of the houses built over the wall, a tall face with a few small windows;
to its right the substructure of the Temple of Venus terrace, with a stair, and on the terrace the Antiquarium, a long
flat-roofed hall with stone arches and white pillars under a white cornice. Esri World Imagery (zoom 19) shows the
Antiquarium's roof about 13 by 39 m with four skylights, about 5 m east of OpenStreetMap's outline for it (way
192396239), which is taken to be traced off; a small white-roofed pavilion at its north end on the ramp; and a dark
open well between the pavilion and the gate, not drawn. The Suburban Baths below the wall to the north, under their
tiled shelter, are a separate monument and are left out.

No dimensions are published for the gate or the Antiquarium. The plan is taken from OpenStreetMap: the passage between
the ruin outlines on either side of Via Marina (ways 192396240 and 192396238), about 8 m wide and 24 m long, the city
wall's line (way 395792282) for the terrace's west edge and the bastion in front of the gate, and the imagery for the
Antiquarium and its skylights. Heights are estimated from the photographs, the openings as scale (the pedestrian
opening taken as about 3 m high, the cart opening about 5.5 m): the gate's face 8.5 m above the threshold, the vault
behind it 7 m (the ramp climbs inside it), the wall-top houses to its left 9.5 m, the terrace 4 m, the bastion 3 m,
the Antiquarium's cornice 9.5 m (5.5 m above the terrace, level with the gate in the photographs) and its pavilion
9 m. All heights are measured from the threshold of the gate; the ground outside falls away west of the wall.

`along` runs east-northeast (bearing 70) up Via Marina through the gate into the city, from the gate's west face at
the pin; `out` runs square to it, to the south-southeast, towards the Antiquarium.
"""


def draw(h):
    s = h.site(70, 40.748509, 14.4830852)
    part = h.part
    p = []
    # The gate: its west face with the two openings, and the vault behind it running up the ramp.
    p.append(part(s.box(0, 8, -4.5, 3.7), 0, 8.5))
    p.append(part(s.box(8, 24, -4.5, 3.7), 0, 7.0))
    # Left of the gate: the tall masonry of the houses built over the wall (OpenStreetMap way 192396240, north part).
    p.append(part(s.ring([(-0.7, -15.8), (6.2, -16.5), (9.9, -4.5), (0, -4.5)]), 0, 9.5))
    # Right of the gate: the bastion in front of the wall, and the Temple of Venus terrace behind the wall's line.
    p.append(part(s.ring([(-14.5, 3.7), (-5.4, 3.7), (-6.5, 11.0), (-8.1, 10.5), (-15.7, 8.0)]), 0, 3.0))
    p.append(part(s.ring([(-5.4, 3.7), (10.5, 3.7), (10.5, 51.5), (-11.5, 51.5), (-6.3, 12.8), (-8.2, 12.8),
                          (-6.5, 11.0)]), 0, 4.0))
    # The Antiquarium: the long hall on the terrace, and the white pavilion at its north end on the ramp.
    p.append(part(s.box(10.5, 23.0, 12.5, 51.5), 0, 9.5))
    p.append(part(s.box(17.0, 23.0, 4.0, 12.5), 0, 9.0))
    # Its four skylights.
    for a, o in ((13.7, 21.2), (20.4, 21.6), (14.5, 43.2), (21.3, 44.4)):
        p.append(part(s.box(a - 1.3, a + 1.3, o - 3.0, o + 3.0), 9.5, 10.3))
    # The ground the gate and the Antiquarium cover.
    o = s.ring([(-0.7, -15.8), (6.2, -16.5), (9.9, -4.5), (24.0, -4.5), (24.0, 3.7), (23.0, 3.7), (23.0, 51.5),
                (-11.5, 51.5), (-6.3, 12.8), (-8.2, 12.8), (-8.1, 10.5), (-15.7, 8.0), (-14.5, 3.7), (0, 3.7)])
    # Its mark on the map: the gate's west face, the low pedestrian opening on the left, the tall cart opening on the right.
    mark = ['###########',
            '###########',
            '#######..##',
            '##..##....#',
            '##..##....#',
            '##..##....#',
            '##..##....#']
    # Seen from below the wall, as in the photographs: the camera looks east-northeast up the ramp at the gate.
    return {'o': [o], 'p': p, 'v': 70, 'g': mark}
