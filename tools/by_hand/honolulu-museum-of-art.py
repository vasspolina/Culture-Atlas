"""Honolulu Museum of Art (formerly the Honolulu Academy of Arts), 900 South Beretania Street, Honolulu (Bertram
Goodhue Associates, completed by Hardie Phillip after Goodhue's death, opened 8 April 1927; later wings to the north:
library 1956, education wing 1960, shop and cafe 1965 and 1969, the Doris Duke Theatre 1977, and John Hara's Henry R.
Luce Pavilion complex, opened 2001, with a two-storey gallery building).

One block between Beretania Street (the front, facing south-south-west onto Thomas Square), Victoria Street, Kinau
Street and the museum's car park toward Ward Avenue. The 1927 building is single-storey galleries under hipped
tile roofs, set around courtyards: the long front with its colonnaded lanai and the entrance in the middle, the
grassed Central Courtyard behind it, the Chinese Courtyard to the west and the small Mediterranean Courtyard to the
east. The later wings close the block toward Kinau Street around further courts (the long middle court with the
cafe, a smaller court and a court under a light roof at the west end). The museum's art school occupies the former
Linekona School across Victoria Street, which is a separate building and is left out, as are Spalding House and
Shangri La, which stand elsewhere.

Sources: OpenStreetMap relation 14355002 "The Honolulu Museum of Art" (outer way 62602962 and five courtyards as
inner rings, no heights), which matches the Esri World Imagery aerial to about 2 m; the outer ring is the outline
here and the courts are left open between the parts. Photographs seen: Wikimedia Commons "Honolulu Museum of Art
from Thomas Square" (the Beretania front, square on), "Honolulu Academy of Arts" (the entrance lanai), and the HABS
survey HI-27 sheets 2 (oblique of the front), 3 (west end: a tall blank-walled gallery with a lower hipped wing
before it), 8 (a courtyard with its tile roofs) and 18 (Goodhue's rendering from Thomas Square: the entrance hall's
roof rises above lower hipped wings on either side). Published: nothing on heights or plan sizes beyond the site
(3.2 acres) and floor area (143,000 sq ft). Estimated: every height, from the photographs (the lanai columns about
3.5 m, the eaves of the front about 5 m, roofs about as tall as the walls under them, the tall galleries about 6.5 m
to the eaves); the layout of the ranges between the courts is read from the aerial. The north wing on Kinau Street is
drawn two storeys, as its roofs are broader and lighter in colour than the 1927 tiles; which part of it is the Luce
Pavilion gallery and which the theatre is not established. A low block at the east end under trees, which
OpenStreetMap includes in the outline but the aerial hides, is drawn low.

Frame: h.site(111) at the pin: `along` runs east-south-east along Beretania Street (toward Victoria Street), `out`
runs south-south-west, toward Beretania Street. The front lanai faces out = +63; Kinau Street lies at out = -12.
"""

OUTLINE = [[-157.8490167, 21.3046402], [-157.8491384, 21.3043488], [-157.8490208, 21.3043062],
           [-157.8491246, 21.3040576], [-157.8488768, 21.3039678], [-157.8489124, 21.3038824],
           [-157.8486922, 21.3038026], [-157.8484927, 21.3037302], [-157.848452, 21.3038277],
           [-157.8482006, 21.3037366], [-157.8481452, 21.3038693], [-157.8480112, 21.3038207],
           [-157.8479515, 21.3039635], [-157.8480798, 21.30401], [-157.8480165, 21.3041615],
           [-157.8478771, 21.304111], [-157.847839, 21.3042023], [-157.8485636, 21.3044649],
           [-157.8485799, 21.3044257], [-157.8487644, 21.3044926], [-157.848744, 21.3045414],
           [-157.8490167, 21.3046402]]

# (along0, along1, out0, out1), eave, top, roof shape; metres in the frame above. Courts are the gaps:
# Central (-50..-33, 33..46), Chinese (-81..-67, 35..44), Mediterranean (-14..-7, 34..44), the long middle court
# (-50..0, 8.5..23), the small north court (-66..-54.5, 8.6..21.7).
TALL, MID, LOW = (6.5, 11.0), (5.0, 9.0), (4.0, 7.0)
PARTS = [
    # 1927, the Beretania front
    ((-68, -22, 50, 63), 5.0, 10.5, 'hipped'),      # entrance hall and colonnaded lanai
    ((-81, -67, 44, 52.6), *LOW, 'hipped'),          # low front wing, west of the entrance
    ((-14, 6.4, 44, 51.5), *LOW, 'hipped'),          # low front wing, east of the entrance
    ((-50, -33, 46, 50), 3.5, 5.5, 'hipped'),        # arcade on the south side of the Central Courtyard
    # 1927, galleries round the Central Courtyard
    ((-67, -50, 21.7, 50), 6.0, 10.5, 'hipped'),     # west range
    ((-33, -14, 23, 50), 6.0, 10.5, 'hipped'),       # east range
    ((-50, -33, 23, 33), *MID, 'hipped'),            # north range
    # 1927, the Oriental wing round the Chinese Courtyard
    ((-96, -81, 19, 52.6), *TALL, 'hipped'),         # tall west gallery (HABS sheet 3)
    ((-81, -67, 19, 35), *MID, 'hipped'),            # north range
    # round the Mediterranean Courtyard
    ((-14, 6.4, 23, 34), *MID, 'hipped'),            # north range
    ((-7, 6.4, 34, 44), *MID, 'hipped'),             # east range
    # later wings toward Kinau Street, west half
    ((-108.7, -96, -12, 22.8), *MID, 'hipped'),      # range along the car park
    ((-96, -78.3, -12, 9), *MID, 'hipped'),          # range on Kinau Street
    ((-78.3, -57.8, -6, 8.6), *MID, 'hipped'),       # range on Kinau Street
    ((-96, -82, 9, 19), 0, 7.0, 'flat'),             # court under a light roof (white on the aerial)
    ((-82, -66, 8.6, 19), *LOW, 'hipped'),           # between it and the small north court
    ((-54.5, -50.4, 8.6, 23), 0, 5.0, 'flat'),       # link between the small and the long court
    # later wings on Kinau Street, east half, drawn two storeys
    ((-57.8, -45, -10.6, 8.5), *MID, 'hipped'),      # west end, dark tiles like the 1927 roofs
    ((-45, 7.3, -10.6, 4), 8.0, 12.5, 'hipped'),     # two storeys, one long roof (lighter at its west end)
    ((7.3, 22.8, -10.2, 0.7), 7.0, 11.0, 'hipped'),
    ((-45, 7.3, 4, 8.5), 0, 4.5, 'flat'),            # lower lean-to on the court side
    # east end, under trees
    ((7.2, 21.5, 18.7, 35.8), 0, 5.0, 'flat'),
]


def draw(h):
    s = h.site(111)
    part = h.part
    p = []
    for (a0, a1, o0, o1), eave, top, shape in PARTS:
        ring = s.box(a0, a1, o0, o1)
        roof = 0 if shape == 'flat' else top - eave
        p.append(part(ring, 0, top, roof, shape))
    # Its mark: the Beretania front, one long hipped tile roof over the colonnade, the door in the middle.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The front faces south-south-west across Beretania Street to Thomas Square: the camera looks north-north-east.
    return {'o': [OUTLINE], 'p': p, 'v': 21, 'g': mark}
