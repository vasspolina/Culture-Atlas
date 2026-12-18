"""Bauhaus building, Gropiusallee 38, Dessau-Rosslau (Walter Gropius, 1925 to 1926; restored 1976 and 1996 to 2006).

The seat of the Stiftung Bauhaus Dessau. OpenStreetMap (relation 14318571, "Bauhaus", and its parts) outlines it well,
and the outline is kept: the glazed workshop wing to the south-west, the north wing across Bauhausstrasse, the two-storey
bridge on four pillars over the street, the one-storey hall wing (Aula, stage, canteen) running east and the five-storey
studio house (Prellerhaus) at its end. Storey counts are published (German Wikipedia: workshop and north wing three
storeys over a cellar, bridge two, hall wing one, Prellerhaus five over a cellar); the heights in metres are estimates
from photographs (Wikimedia Commons: the south-west view with the grey stair tower and its vertical BAUHAUS lettering,
"Dessau_Bauhaus-Gebaeude_asv2024-06_img1"; the bridge seen from Bauhausstrasse, "Bauhaus-Dessau_Verbindung"; the
Prellerhaus balconies; the glazed entrance stair) and Esri satellite imagery: workshop wing 15.5 m, its recessed dark
cellar 2 m under the curtain wall, the south stair tower 16 m, north wing 13.5 m, bridge 5 to 13.5 m, hall wing 6 m with
the stage at 8.5 m, Prellerhaus 17.5 m with a roof structure to 20 m. `along` runs north-north-west (bearing 338) up
the workshop wing towards Bauhausstrasse; `out` runs east-north-east, away from Gropiusallee. The origin is the bridge's
south-east corner; the street passes under the bridge at along = 18.
"""


def draw(h):
    s = h.site(338, 51.8394, 12.227458)
    part = h.part
    p = []
    # The workshop wing: the curtain wall from 2 m up, over a cellar set back on the west and north.
    p.append(part(s.box(-43.5, 4.0, -30.4, -15.0), 0, 2.0))
    p.append(part(s.box(-43.5, 5.0, -31.4, -15.0), 2.0, 15.5))
    # Its east section with the glazed entrance stair on Bauhausstrasse, and the stair head on the roof.
    p.append(part(s.box(-11.5, 4.3, -15.0, -8.8), 0, 15.5))
    p.append(part(s.box(-11.4, -5.7, -23.4, -17.9), 15.5, 18.0))
    # The grey stair tower at the south end, with the lettering.
    p.append(part(s.box(-56.8, -43.5, -21.7, -14.8), 0, 16.0))
    # Where the bridge lands, between the workshop wing and the hall wing.
    p.append(part(s.box(-15.9, 0.0, -8.8, 0.0), 0, 13.5))
    # The bridge over Bauhausstrasse: two storeys on four pillars.
    p.append(part(s.ring([(0, 0), (30.4, -0.3), (30.1, -9.5), (4.3, -8.9)]), 5.0, 13.5))
    for a, o in ((10.5, -7.5), (10.7, -3.6), (23.3, -8.0), (23.4, -3.3)):
        p.append(part(s.box(a - 0.9, a + 0.9, o - 0.9, o + 0.9), 0, 5.0))
    # The north wing (the former trade school), across the street.
    p.append(part(s.ring([(30.0, -18.2), (30.4, -0.3), (49.3, -0.2), (49.2, -38.2), (29.7, -37.8)]), 0, 13.5))
    # The hall wing (Aula, stage, canteen), one storey on a raised cellar, the stage a little higher.
    p.append(part(s.box(-15.9, 0.2, 0.0, 24.3), 0, 6.0))
    p.append(part(s.box(-11.0, -4.4, 6.7, 14.2), 6.0, 8.5))
    # The Prellerhaus: five storeys of studios, a roof structure, and the balconies on the east front.
    p.append(part(s.box(-15.7, 3.5, 24.3, 35.6), 0, 17.5))
    p.append(part(s.box(-10.8, 0.8, 26.3, 31.5), 17.5, 20.0))
    for i in range(5):
        z = 3.6 + 3.0 * i
        p.append(part(s.box(-2.5, 3.5, 35.6, 37.0), z, z + 0.35))
    # The ground it covers, as OpenStreetMap outlines it.
    outline = [(0.2, 24.2), (0.0, 0.0), (49.3, -0.2), (49.2, -38.2), (29.7, -37.8), (30.1, -9.5), (4.3, -8.9), (4.3, -15.8),
               (5.1, -15.8), (5.0, -31.4), (-43.5, -31.4), (-43.5, -21.7), (-56.8, -21.7), (-56.7, -14.8), (-11.5, -15.0),
               (-11.5, -8.8), (-15.9, -8.7), (-15.7, 35.6), (3.5, 35.5), (3.4, 24.2)]
    o = s.ring(outline)
    # Its mark: the glazed workshop wing in its grid, and the solid stair tower with the letters down it.
    mark = ['.......####',
            '.......#.##',
            '###########',
            '#.#.#.##.##',
            '###########',
            '#.#.#.##.##',
            '###########',
            '#.#.#.##.##',
            '###########',
            '.......####',
            '.#.#.#.####']
    # Seen from the south-west, as in the best-known photographs: the camera looks north-north-east at the curtain wall
    # along Gropiusallee and the grey tower.
    return {'o': [o], 'p': p, 'v': 30, 'g': mark}
