"""Moco Museum, Honthorststraat 20, Amsterdam: Villa Alsberg, a detached town villa by Eduard Cuypers (1904, BAG year
of building 1906), brick with stone dressings and half-timbered gables, on the north-east edge of the Museumplein. Moco
has used it since 2016.

OpenStreetMap maps it as one ring with no height (way 277108702, "Villa Alsberg", BAG pand 0363100012157619), so it
is drawn here. Sources: the 3D BAG (v2025-09, AHN4 point cloud of 2020) LoD 2.2 model of the pand, whose roof surfaces
give the heights below; and photographs on Wikimedia Commons ("Voor- en rechter zijgevel - Amsterdam - 20017574 -
RCE.jpg": the front and the north-west side; "Vrijstaande villa.jpg" and "Moco Museum (42513993102).jpg": the front;
"Honthorststraat 20.JPG": the south-east side to the Museumplein with its conservatory).
The pieces:
  - the main block, three storeys on a raised basement under a steep hipped slate roof;
  - on the front (to Honthorststraat) a projecting bay under a half-timbered gable, with the entrance arch below;
  - beside it, at the rounded east corner, a low one-storey bay;
  - on the south-east side a cross wing whose half-timbered gable faces the Museumplein, with a low glazed
    conservatory in front of it;
  - the tall square chimney at the front's west corner, rising well above the roof;
  - a smaller gable on the north-west side and a low lean-to at the back of that side.
Measured (3D BAG, above the ground at 0.69 m NAP): main ridge 18.6 m, eaves about 11.5 m, south-east gable ridge
16.4 m, low east bay 6.7 m, conservatory 5.5 to 6.8 m, back lean-to about 10 m. Estimated: the front gable's peak
(17.5 m; the 3D BAG flattens it to 15.4 m, but the photographs show it reaching nearly to the main ridge), the chimney
(21.5 m, from the photographs: about 3 m above the ridge), the north-west gable (15 m). Left out: the round dormer
on the main roof, the balconies and the smaller chimneys.

`along` runs north-east (bearing 59), towards Honthorststraat, which the front faces; `out` runs south-east (149),
towards the Museumplein. The origin is the pin, which stands inside the villa: on the building. Plan positions are
read from the OpenStreetMap (BAG) ring in this frame.
"""

# The BAG footprint as OpenStreetMap maps it (along, out), in the frame below.
OUTLINE = [(3.9, 3.1), (3.7, 3.6), (3.3, 3.9), (2.9, 4.2), (2.5, 4.3), (2.5, 11.6), (-3.7, 11.5), (-3.7, 7.7),
           (-6.9, 7.6), (-6.9, 6.2), (-11.5, 6.2), (-11.5, -6.9), (-11.4, -9.6), (-9.5, -9.6), (-9.5, -11.1),
           (-3.1, -11.1), (-3.1, -9.5), (1.4, -9.5), (1.2, -4.2), (4.1, -4.0)]

B = 59    # bearing of `along`


def draw(h):
    s = h.site(B)
    part = h.part
    p = []
    # The main block: walls to the eaves at 11.5 m, hipped roof to the ridge at 18.6 m.
    p.append(part(s.box(-11.5, 1.3, -9.5, 6.2), 0, 18.6, 7.1, 'hipped'))
    # The south-east cross wing: its gable faces the Museumplein, ridge 16.4 m running south-east.
    q = part(s.box(-6.9, 2.5, 1.0, 7.7), 0, 16.4, 4.9, 'gabled')
    q[5] = B             # slopes fall north-east and south-west: the gable faces south-east
    p.append(q)
    # The front bay under its gable, facing Honthorststraat.
    q = part(s.box(-1.0, 4.0, -4.1, 1.0), 0, 17.5, 5.0, 'gabled')
    q[5] = B + 90        # slopes fall south-east and north-west: the gable faces north-east
    p.append(q)
    # The low bay at the rounded east corner.
    p.append(part(s.ring([(2.5, 1.0), (4.0, 1.0), (4.0, 3.0), (3.7, 3.6), (3.3, 3.9), (2.9, 4.2), (2.5, 4.3)]), 0, 6.7))
    # The conservatory in front of the south-east wing.
    p.append(part(s.box(-3.7, 2.5, 7.7, 11.6), 0, 6.5))
    # The smaller gable on the north-west side and the lean-to behind it.
    q = part(s.box(-6.2, -3.1, -9.6, -6.0), 0, 15.0, 2.5, 'gabled')
    q[5] = B
    p.append(q)
    p.append(part(s.box(-9.5, -3.1, -11.1, -9.5), 0, 10.0))
    # The tall chimney at the front's west corner.
    p.append(part(s.box(0.3, 1.5, -9.6, -8.2), 0, 21.5))
    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 215,     # looking south-west at the front, with the Museumplein side in view
        'g': ['........#..',
              '....#...#..',
              '...###..#..',
              '..#####.#..',
              '.##...#####',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.##.#.##',
              '###########',
              '###########'],
    }
