"""The Mint Museum: Mint Museum Uptown, 500 South Tryon Street, Charlotte (Machado Silvetti with Clark Patterson Lee, 2010).

The record's pin and address are the Uptown building at the Levine Center for the Arts. The Mint's other site,
Mint Museum Randolph (the former United States Mint building, 2730 Randolph Road), is about 4 km away and is not drawn.

Sources: OpenStreetMap's outline of "Mint Museum Uptown" (way 131139755, height 31 m, used as the outline); the view
from the corner of South Tryon Street and Levine Avenue of the Arts (Wikimedia Commons, "Mint Museum in uptown
Charlotte, North Carolina.jpg"), the entrance and plaza views ("MintMuseumCharlotte.JPG", "Mint Museum Uptown plaza
lights Late December 26, 2025.jpg") and Esri satellite imagery. Published: five floors, 145,000 sq ft (Wikipedia);
the east front's "open door" facing the plaza on Tryon Street (the architects). Museum Tower (43 storeys, 2017) stands
on the back of the museum, on its own OpenStreetMap outline from out = 61 m to Church Street; it is a separate
building and is not drawn here.

Estimated from the photographs, scaled from people at the door: the overall height, about 34 m; the stone frame of the
front, its right leg full height on a recessed glazed ground floor, its left leg stopping some 3 m under the deep
roof overhang, and the glazed slot of the atrium between the two; the set-back seam about 56 m down the side on Levine
Avenue of the Arts.

`along` runs along the Tryon Street front from the corner on Levine Avenue of the Arts (0) southwest to the Duke
Energy Center side (43); `out` runs from the front back to South Church Street (98).
"""


def draw(h):
    s = h.site(228, 35.2243237, -80.8478304)
    part = h.part
    H = 34.0
    p = []
    # The body behind the front frame, to the seam on the side street.
    p.append(part(s.box(0.5, 42.5, 10, 56), 0, H))
    # The seam: the long side steps in for a few metres.
    p.append(part(s.box(3.5, 42.5, 56, 61), 0, H - 1))
    # The back, under Museum Tower, to Church Street.
    p.append(part(s.box(1.5, 41.5, 61, 98), 0, 32.0))
    # The front frame. Right leg (on the Levine Avenue corner): full height, lifted on a recessed glazed ground floor.
    p.append(part(s.box(3, 20, 4, 10), 0, 11.0))
    p.append(part(s.box(0, 20, 0, 10), 11.0, H))
    # The atrium: a glazed slot set back between the legs, up to the soffit.
    p.append(part(s.box(20, 27, 5, 10), 0, 30.0))
    # Left leg: a lower stone block, also on a glazed ground floor.
    p.append(part(s.box(27, 42, 4, 10), 0, 12.0))
    p.append(part(s.box(27, 43, 0, 10), 12.0, 27.0))
    # The roof beam over the atrium and the left leg: the deep overhang with its dark soffit at 30 m.
    p.append(part(s.box(20, 43, 0, 10), 30.0, H))
    # The ground as OpenStreetMap outlines the museum (way 131139755).
    o = [[-80.8478304, 35.2243237], [-80.8482804, 35.2247225], [-80.8485614, 35.2249715], [-80.8488905, 35.2247405],
         [-80.8486258, 35.224487], [-80.8481897, 35.2240695], [-80.8478304, 35.2243237]]
    # Its mark: the front as an open door, the beam across the top, the tall right leg, the low left block, the slot.
    mark = ['###########',
            '#....######',
            '#....######',
            '####.######',
            '####.######',
            '####.######',
            '####.######',
            '####.######',
            '....#......',
            '....#......',
            '###########']
    # Seen from the plaza on Tryon Street, a little from the Levine Avenue corner as in the photographs.
    return {'o': [o], 'p': p, 'v': 300, 'g': mark}
