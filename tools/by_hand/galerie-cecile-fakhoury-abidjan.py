"""Galerie Cécile Fakhoury, boulevard Latrille, Cocody, Abidjan (opened 2012): one windowless single-storey block of
pale rendered concrete with a flat roof, about 26 by 13 m, standing under a great fig tree. The entrance is a deep
square recess in the middle of the short south-east end, which faces the forecourt; the long south-west side opens
to the lawn through glass.

Sources: OpenStreetMap way 536106369, one of whose corners carries the gallery's name, for the outline; the Esri
aerial of March 2025 shows the same roof a few metres to the east. Photographs of the front (cecilefakhoury.com,
tourlandmarks.com) and a corner view with the lawn side (somethingcurated.com, 2021) show which end is the front.

No height is published. Read from the front photograph: the front is the 12.6 m end, which makes the wall 6.3 m
and the recess about 3 m wide and 2.9 m high. The lower block seen to the right of the front is not drawn: its
place could not be read from the aerial under the trees.

along runs east, out runs south (bearing 90) from the pin.
"""


def draw(h):
    s = h.site(90)
    A, B, C, D = (-17.7, -15.8), (-24.5, -4.8), (-2.8, 8.8), (4.0, -1.8)
    f = s.front(C, D, A)            # the front, from its lawn corner to its road corner
    n = f.long
    a0, a1, deep = n / 2 - 1.5, n / 2 + 1.5, -2.0
    foot = [A, B, C, f.at(a0, 0), f.at(a0, deep), f.at(a1, deep), f.at(a1, 0), D]
    return {
        'o': [s.ring([A, B, C, D])],
        'p': [h.part(s.ring(foot), 0, 2.9), h.part(s.ring([A, B, C, D]), 2.9, 6.3)],
        'v': 303,           # from the forecourt, at the entrance
        'g': ['###########',
              '###########',
              '###########',
              '####...####',
              '####...####',
              '####...####'],
    }
