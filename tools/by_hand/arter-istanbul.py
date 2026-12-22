"""Arter, Irmak Caddesi 13, Dolapdere, Istanbul (Grimshaw with Turgut Alton Architects; competition 2012, opened 2019).

Sources: two street photographs on Wikimedia Commons ("Arter Dolapdere.jpg", from the south-west corner; "Arter art
museum.jpg", square to the Irmak Caddesi front), Esri satellite imagery of the roof, OpenStreetMap's 2020 footprint
(ways 572393561, 766745263, 572393579) and the published floor area (17,050 to 18,000 m2, six gallery floors over the
basements, a triple-height entrance gallery running from the street through to the park behind). No height is
published: the heights (the soffit over the lower volumes at about 16 m) are estimated from the photographs (a dark ground floor of about 4.5 m, the tiled box to about
30 m, a glazed top floor flush with the end wall to about 34.5 m, dark plant rooms set back above it). The upper box
oversails the ground floor at the south-west end (seen in the corner photograph); its back edge follows the roof seen
from above. `along` runs north-east up Irmak Caddesi along the street front; `out` runs square to it towards the street
(south-east); the street front is at out = 11.5, the building from along = -24.4 to 33.2.
"""


def draw(h):
    s = h.site(48.4)
    part = h.part
    p = []
    # The ground the building covers, as OpenStreetMap outlines it: the front strip, the main block and the low annex.
    ground = [(-24.4, 11.5), (33.2, 11.5), (33.2, 3.7), (24.1, 3.7), (24.0, -8.4), (30.3, -8.4), (30.2, -18.6),
              (23.8, -18.6), (23.8, -25.7), (-14.4, -25.5), (-14.4, -12.8), (-26.9, -13.1), (-27.1, -7.8),
              (-14.4, -7.5), (-14.3, 3.9), (-24.4, 3.9)]
    o = s.ring(ground)
    # The dark, glazed ground floor.
    p.append(part(o, 0, 4.5))
    # The lower tiled volume, set back at the south-west corner, with the glazed slot of the entrance gallery.
    p.append(part(s.box(-20.0, -3.0, -24.0, 11.5), 4.5, 16.0))
    p.append(part(s.box(9.0, 33.2, -25.0, 10.8), 4.5, 16.0))
    p.append(part(s.box(-3.0, 9.0, -24.0, 9.5), 4.5, 17.0))
    # The perforated screen that stands a little proud of the front, left of the slot.
    p.append(part(s.box(-20.0, -3.0, 11.5, 12.1), 4.5, 16.0))
    # The upper tiled box, the full length of the front, oversailing the corner.
    upper = s.ring([(-24.4, 11.5), (33.2, 11.5), (33.2, -22.0), (26.0, -26.0), (-24.4, -21.0)])
    p.append(part(upper, 16.0, 30.0))
    # The glazed top floor over the south-west half, flush with the end wall, set back from the street.
    p.append(part(s.box(-24.4, 2.0, -21.0, 9.0), 30.0, 34.5))
    # The roof terrace's low parapet in the middle, and the dark plant rooms set back on the roof.
    p.append(part(s.box(2.0, 12.0, -20.0, 9.0), 30.0, 31.1))
    p.append(part(s.box(-19.0, -1.0, -19.0, 2.0), 34.5, 37.5))
    p.append(part(s.box(12.0, 31.0, -21.0, 3.0), 30.0, 34.0))
    mark = ['..###...##.',
            '#####......',
            '###########',
            '###########',
            '###########',
            '####..#####',
            '####..#####',
            '#.........#']
    # The street front faces south-east: the camera looks north-west across Irmak Caddesi.
    return {'o': [o], 'p': p, 'v': 318, 'g': mark}
