"""Mawson's Huts, Cape Denison, Commonwealth Bay: the Main Hut (Australasian Antarctic Expedition, built January to
March 1912 to Alfred Hodgeman's plans from two huts prefabricated in Sydney and Melbourne).

Two timber huts under two roofs. The living hut is a single room 7.3 m square under a pyramid roof. The roof runs on
at the same pitch over a 1.5 m verandah on its west, south and east sides, so the eaves come down to little above the
ground. The workshop, 5.5 by 4.9 m, adjoins its north side under its own hipped roof, with 1.5 m verandahs on its east
and west. The plan dimensions and the arrangement are published: the ASPA 162 management plan (Antarctic Treaty) and
the Australian Antarctic Division's Main Hut page. The ASPA plan also gives the hut's position as 67 00 31 S,
142 39 39 E. That matches the pin to the whole second, about 30 m north-south and 12 m east-west.

Photographs seen: Wikimedia Commons "Mawsons Hut at Cape Denison.jpg" (modern, from the north-northeast and above:
the workshop's hipped roof in front, the pyramid behind it to the left) and "Mawson main base.jpg" (Frank Hurley,
1912, both roofs side on, with the stove flue). No aerial or satellite view was found (Esri has no imagery here and
OpenStreetMap maps no building at Cape Denison), so the hut is set square to the compass, workshop to the north, as
the published description puts it. Its true rotation is unconfirmed.

No height is published. All heights are estimates from the two photographs, with packing cases and the 1.5 m
verandah for scale: verandah eaves 1.6 m, pyramid apex 5.3 m (a pitch of about 35 degrees), workshop eaves 2.0 m and
ridge 3.8 m, the flagpole at the apex to 6.8 m. Left out: the 1912 west hangar (gone), the skylights, the
Transit Hut ruin, and the Magnetograph House and Absolute Magnetic Hut. The last two stand about 250 to 400 m to
the north and northeast; the two published sets of coordinates for them disagree, and drawing them that far off
would leave the Main Hut a speck in the view.

`along` runs east, `out` runs south; the origin is the middle of the living hut, at the pin.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    p = [
        # Living hut and its verandah: walls to the low eaves, closed at the north corners beside the workshop.
        part(s.box(-5.15, 5.15, -5.15, 5.15), 0, 1.6),
        # The pyramid roof, square over the room and its verandah; its north foot runs into the workshop.
        part(s.box(-5.15, 5.15, -5.15, 5.15), 1.6, 5.3, 3.7, 'pyramidal'),
        # Workshop with its east and west verandahs, under a hipped roof whose ridge runs east-west.
        part(s.box(-4.25, 4.25, -8.55, -3.65), 0, 2.0),
        part(s.box(-4.25, 4.25, -8.55, -3.65), 2.0, 3.8, 1.8, 'hipped'),
        # The stove flue on the pyramid's north slope and the flagpole at its apex.
        part(s.box(-0.95, -0.65, -2.0, -1.7), 3.6, 5.9),
        part(s.box(-0.1, 0.1, -0.1, 0.1), 5.0, 6.8),
    ]
    o = s.ring([(-5.15, 5.15), (5.15, 5.15), (5.15, -5.15), (4.25, -5.15), (4.25, -8.55), (-4.25, -8.55),
                (-4.25, -5.15), (-5.15, -5.15)])
    # The modern view from the north: the pyramid with its pole, the workshop's hipped roof in front of it.
    g = ['...#.......',
         '...#.......',
         '..###......',
         '.#####.....',
         '#######....',
         '#####.####.',
         '####.######',
         '###########',
         '..#########']
    # From Boat Harbour, north-northeast of the hut, looking south-southwest: workshop in front, pyramid behind.
    return {'o': [o], 'p': p, 'v': 200, 'g': g}
