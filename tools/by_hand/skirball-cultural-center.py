"""Skirball Cultural Center, 2701 North Sepulveda Boulevard, Los Angeles (Moshe Safdie; opened April 1996, built out in
four phases to 2013).

The pin stands at the junction of the main building's north cluster and its entrance hall. Drawn: the one joined building
that OpenStreetMap outlines as "Skirball Cultural Center" (way 419974642, LA County footprint, height 16.1 m, 1994),
running about 200 m down the hillside beside Sepulveda Boulevard. From north to south it is: three stainless-steel
barrel-vaulted wings round a garden court, with a curved arcade closing the court's south-west side; a round,
banded-granite drum at the court's east corner; the entrance hall with its glass vault; the galleries under four
parallel vaults running north-south, with a stone tower at their north-east corner and a semicircular apse to the
west; a round court; and the long vaulted hall at the south end, beside the Rainbow Arbor garden (most likely the
Noah's Ark galleries, 2007). Left out, as separate buildings that OpenStreetMap maps apart and the aerial shows standing
apart: Ahmanson Hall with its semicircular Cotsen Auditorium, just north of the court (ways 419975862, 419976097), and
Herscher Hall and the Guerin Pavilion (2013) beyond it. Also left out is the white fabric canopy over the round sunken
garden west of the south hall, which is a tent and not part of the building.

Sources: the OpenStreetMap outline, which matches Esri World Imagery to about 3 m; the aerial for the number, place and
direction of the vaults; Wikimedia Commons "Skirball Architecture.jpg" (from the entrance forecourt, looking north-west:
the vaulted gallery block and tower on the left, the entrance and glass vault in the middle, the drum on the right) and
"Skirball Cultural Center, Los Angeles.JPG" (the entrance and glass vault); Safdie Architects and Wikipedia (concrete
frame, stainless-steel vaulted roofs, 170,000 sq ft).
Published: only the 16.1 m height of the LA County footprint. Estimated from the photograph: the gallery walls 8 m and
their vault crowns 13 m; the court wings 10 m with vaults to 14.5 m; the drum 11 m; the tower 15 m; the entrance
glass vault 11 m; the arcade and the low links 4.5 m. The south hall's walls (5.5 m) and crown (12 m) are estimated
from its width on the aerial; no photograph of it was seen. The hillside rises to the west; all parts stand on 0.

Frames, all at the pin: `m` = h.site(3.1), along runs north up Sepulveda, out runs east toward the road (the gallery
block is square to it); `n` = h.site(48.5), the court and its wings (along north-east, out south-east); `s` =
h.site(28.7), the south hall (along north-north-east, out east-south-east).
"""
import math

# Way 419974642 in the frame m (along, out), corner by corner, from OpenStreetMap.
OUTLINE = [
    (-140.2, -29.5), (-92.5, -6.9), (-93.1, -5.8), (-87.9, -3.3), (-86.9, -4.2), (-85.6, -4.8), (-84.4, -5.1),
    (-81.9, -5.5), (-80.5, -5.2), (-79.9, -5.0), (-77.7, -3.8), (-76.8, -3.0), (-75.6, -1.3), (-75.1, 0.4),
    (-74.9, 2.5), (-74.8, 3.1), (-72.1, 4.5), (-66.9, 4.5), (-66.8, -2.0), (-60.9, -1.9), (-60.8, -6.3),
    (-49.8, -6.2), (-49.8, -7.3), (-49.4, -9.0), (-48.6, -10.5), (-47.6, -11.6), (-46.0, -12.5), (-44.6, -13.0),
    (-43.2, -13.2), (-41.8, -13.1), (-39.9, -12.6), (-38.4, -11.8), (-37.4, -10.7), (-36.7, -9.5), (-36.2, -8.5),
    (-35.8, -6.4), (-35.8, 5.2), (-13.4, 5.1), (-13.4, 15.9), (-3.2, 15.9), (-3.3, 5.1), (0.5, 5.1), (0.2, 3.4),
    (-0.2, 2.1), (-1.5, -0.0), (-2.5, -1.3), (-1.7, -1.9), (2.1, -5.6), (0.7, -7.1), (2.9, -9.2), (4.4, -7.6),
    (6.2, -9.4), (4.3, -11.4), (2.9, -13.6), (1.7, -16.4), (1.0, -19.8), (0.8, -22.8), (1.3, -26.0), (2.4, -29.2),
    (4.1, -32.0), (6.3, -34.6), (8.9, -36.5), (10.7, -34.2), (8.4, -32.4), (6.6, -30.3), (5.1, -27.5), (4.4, -25.1),
    (4.2, -22.1), (4.4, -19.2), (5.0, -16.8), (6.5, -14.1), (8.4, -11.4), (23.6, 4.0), (44.9, -16.8), (29.6, -32.3),
    (39.7, -42.2), (57.3, -24.3), (51.0, -18.1), (51.5, -17.7), (51.7, -17.0), (51.7, -16.5), (51.5, -15.9),
    (51.0, -15.1), (57.3, -8.9), (31.5, 16.3), (35.8, 20.7), (36.6, 20.3), (37.5, 20.3), (38.2, 20.6), (38.8, 21.5),
    (39.0, 22.3), (38.8, 23.2), (38.3, 23.9), (37.6, 24.3), (36.6, 24.4), (35.5, 23.8), (34.9, 26.0), (33.9, 28.0),
    (33.0, 29.3), (31.0, 31.3), (29.3, 32.5), (27.5, 33.2), (24.9, 33.8), (23.3, 33.9), (21.2, 33.6), (18.9, 32.9),
    (16.8, 31.7), (14.7, 29.8), (13.1, 27.5), (11.6, 24.4), (6.3, 19.0), (0.4, 24.8), (-0.1, 24.7), (-0.1, 27.3),
    (-0.5, 27.3), (-0.5, 30.0), (-16.7, 30.0), (-16.7, 27.3), (-17.1, 27.3), (-17.1, 24.6), (-24.5, 24.6),
    (-24.5, 38.0), (-27.9, 38.0), (-27.9, 41.2), (-47.6, 41.2), (-47.6, 40.5), (-57.7, 40.5), (-57.7, 41.1),
    (-61.7, 41.1), (-61.7, 36.8), (-61.3, 36.8), (-61.3, 29.8), (-72.1, 29.8), (-72.1, 15.7), (-72.6, 15.7),
    (-72.6, 7.5), (-75.7, 5.9), (-77.4, 7.6), (-78.6, 8.3), (-81.4, 9.5), (-82.5, 9.7), (-84.9, 9.5), (-85.2, 9.4),
    (-84.6, 8.0), (-86.6, 7.3), (-87.1, 8.3), (-88.0, 7.5), (-89.2, 6.1), (-89.8, 4.9), (-90.2, 3.4), (-90.3, 2.0),
    (-90.2, 1.0), (-89.6, -1.2), (-94.2, -3.6), (-99.8, 8.1), (-120.1, -1.6), (-118.9, -4.0), (-125.8, -7.3),
    (-127.0, -4.9), (-147.3, -14.6)]


def draw(h):
    m, n, s = h.site(3.1), h.site(48.5), h.site(28.7)
    part = h.part
    p = []
    outline = m.ring(OUTLINE)
    # Everything the footprint covers, at the height of the arcade, the links and the round court (4.5 m).
    p.append(part(outline, 0, 4.5))

    # The court cluster (frame n). North-west wing, north-east wing and south-east wing, each a wall block with a
    # stainless-steel barrel vault along it; the court lies between them (along -2.2..19.4, out -43.7..-14).
    p.append(part(n.box(-2.1, 22.9, -57.9, -43.7), 0, 10.0))
    p.append(part(n.box(-2.1, 22.9, -55.5, -44.5), 10.0, 14.5, 4.5, 'round'))
    p.append(part(n.box(19.4, 33.9, -47.1, -11.0), 0, 10.0))
    p.append(part(n.box(23.4, 33.6, -47.0, -11.5), 10.0, 14.5, 4.5, 'round'))
    p.append(part(n.box(-2.5, 19.4, -14.0, -3.5), 0, 9.0))
    p.append(part(n.box(-2.5, 19.4, -13.5, -4.0), 9.0, 13.0, 4.0, 'round'))
    # The flat-roofed link between the south-east wing, the drum and the entrance hall.
    p.append(part(n.box(-2.5, 24.0, -3.5, 9.0), 0, 8.0))
    # The banded drum at the court's east corner, and the small stair turret where it meets the north-east wing.
    p.append(part(n.circle(32.1, -1.5, 12.1), 0, 11.0))
    p.append(part(n.circle(41.8, -10.6, 2.1, 16), 0, 11.5))

    # The entrance hall (frame m): the hall east of the glass vault, and the glass vault over the entrance itself.
    p.append(part(m.box(-16.7, 0.5, 15.9, 30.0), 0, 8.0))
    p.append(part(m.box(-13.4, -3.2, 5.1, 15.9), 0, 7.5))
    p.append(part(m.box(-13.4, -3.2, 6.0, 15.0), 7.5, 11.0, 3.5, 'round'))
    # The flat-roofed front of the galleries, facing the forecourt.
    p.append(part(m.ring([(-16.7, 5.1), (-16.7, 30.0), (-24.5, 30.0), (-24.5, 38.0), (-27.9, 38.0), (-27.9, 5.1)]), 0, 8.5))
    # The gallery block: walls to 8 m, four parallel vaults running north-south to 13 m (west to east: the vault in
    # the apse wing, then the long one, then two shorter ones), and the stone tower at the north-east corner.
    p.append(part(m.ring([(-27.9, 5.1), (-27.9, 41.2), (-61.7, 41.2), (-61.7, 29.8), (-72.1, 29.8), (-72.1, 5.1)]), 0, 8.0))
    p.append(part(m.box(-60.8, -35.8, -6.3, 5.1), 0, 7.0))
    p.append(part(m.box(-58.0, -37.5, -5.0, 2.5), 7.0, 12.0, 5.0, 'round'))
    p.append(part(m.box(-70.0, -27.5, 5.0, 16.0), 8.0, 13.0, 5.0, 'round'))
    p.append(part(m.box(-60.0, -28.0, 16.5, 27.0), 8.0, 13.0, 5.0, 'round'))
    p.append(part(m.box(-50.0, -29.0, 27.5, 38.0), 8.0, 13.0, 5.0, 'round'))
    p.append(part(m.box(-29.5, -24.5, 37.0, 41.5), 0, 15.0))
    # The low semicircular apse on the gallery block's west side.
    apse = [(-42.9 + 7.1 * math.cos(math.radians(d)), -6.1 + 7.1 * math.sin(math.radians(d))) for d in range(90, 271, 15)]
    p.append(part(m.ring(apse), 0, 6.0))

    # The long south hall (frame s): a broad barrel vault, with a low strip along its east side.
    p.append(part(s.box(-139.2, -86.4, 33.9, 47.8), 0, 12.0, 6.5, 'round'))
    p.append(part(s.box(-139.2, -86.4, 47.8, 50.5), 0, 4.5))

    # Its mark: the view from the forecourt, the tower beside the gallery front and its vault ends.
    mark = ['##.........',
            '##.###.###.',
            '###########',
            '###########',
            '##.#.#..#.#',
            '###########']
    # Seen from the entrance forecourt on the east, as in the photograph: the camera looks north-west.
    return {'o': [outline], 'p': p, 'v': 295, 'g': mark}
