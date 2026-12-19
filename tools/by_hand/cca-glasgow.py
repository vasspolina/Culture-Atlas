"""Centre for Contemporary Arts (CCA), 350 Sauchiehall Street, Glasgow: Alexander 'Greek' Thomson's Grecian
Chambers (Grecian Buildings), 336-356 Sauchiehall Street and 1 Scott Street, 1867 to 1868 (Historic Environment
Scotland gives 1865; Category A, LB33193), and the buildings behind it joined to it round a glazed courtyard when
Page\\Park made the arts centre over in 1998 to 2001 (a villa behind and a building on Scott Street were taken in).

The record is the block OpenStreetMap maps as way 60085920 (3 levels, no name), on the north-west corner of
Sauchiehall Street and Scott Street. The CCA's own OpenStreetMap point (Wikidata Q1023021) stands inside it, over the
glazed courtyard. Its outline is used as mapped: about 39 m along Sauchiehall Street and 39 m up Scott Street, which
the aerial view below confirms.

Sources: the HES listing (three storeys; 15 bays to Sauchiehall Street, 5 to Scott Street; a squat-columned eaves
gallery on the second floor; eaves frieze, cornice and raised parapet, block pediments with anthemion acroteria);
Wikipedia "Centre for Contemporary Arts". Photographs seen, all on Wikimedia Commons: "336-356 Sauchiehall Street,
Grecian Chambers" (the front from the east), "Grecian Chambers On Sauchiehall Street (34306687993)" (the corner from
the south-east, with the Scott Street return), and "CCA Courtyard Open To The Sjy (34991407741)" (the courtyard: a
flat glazed roof over four storeys of rubble wall on the east, galleries on the west, the stone back of the villa at
the far end). Plan of the roofs behind the front from Esri World Imagery at zoom 19: a double hipped slate roof over
the front range, a hipped return down Scott Street, a long hipped west wing, the glazed courtyard roof in the middle,
a hipped roof behind it (the villa), flat roofs along Scott Street and along the back.

No heights are published. Estimated from the photographs and storey counts: the front to its cornice and parapet at
15.5 m, the end pavilions' blocking courses at 16.8 m with acroteria to about 18 m, the front's slate roofs, hidden
behind the parapet from the street, to 18.5 m; the west wing 13 m to its eaves, 16 m to its ridge; the Scott Street
building 15 m; the courtyard's glass roof at 14 m; the villa 9.5 m to its eaves and 12.5 m to its ridge; the low
range along the back 8 m. Scott Street climbs steeply north; heights are taken from the ground beside each part.

Frame: h.site(281.65) at the mapped south-east corner (Sauchiehall Street at Scott Street). `along` runs
west-north-west down the Sauchiehall Street front from the corner; `out` runs north-north-east into the block, up
Scott Street. The front stands at out = 0 and runs to along = 39; Scott Street is at along = 0.
"""

LAT, LON, BEARING = 55.8656823, -4.2647854, 281.65

# The mapped outline (way 60085920), [lon, lat].
OUTLINE = [[-4.2646689, 55.8660294], [-4.2652761, 55.8660936], [-4.2653978, 55.8657529], [-4.2647854, 55.8656823],
           [-4.2647296, 55.8658484], [-4.2646689, 55.8660294]]


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []
    # Thomson's Grecian Chambers: the Sauchiehall Street range to its cornice and parapet, and the return up Scott Street.
    p.append(part(s.box(0.0, 39.0, 0.0, 15.5), 0, 15.5))
    p.append(part(s.box(0.0, 8.5, 15.5, 19.5), 0, 15.5))
    # Its two slate roofs behind the parapet (a double pile) and the hipped roof of the return.
    p.append(part(s.box(1.0, 38.0, 1.0, 8.2), 15.5, 18.5, 3.0, 'hipped'))
    p.append(part(s.box(1.0, 38.0, 8.0, 15.0), 15.5, 18.5, 3.0, 'hipped'))
    q = part(s.box(1.0, 8.0, 8.0, 19.0), 15.5, 18.5, 3.0, 'hipped')
    q[6] = 1   # ridge runs up Scott Street
    p.append(q)
    # The end pavilions' raised blocking courses (block pediments) at the corner and the west end, with acroteria.
    p.append(part(s.box(0.0, 6.5, 0.0, 2.0), 15.5, 16.8))
    p.append(part(s.box(0.0, 2.0, 0.0, 6.5), 15.5, 16.8))
    p.append(part(s.box(32.5, 39.0, 0.0, 2.0), 15.5, 16.8))
    for a, o in ((0.7, 0.7), (38.3, 0.7)):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), 16.8, 18.0, 1.2, 'pyramidal'))
    # The west wing behind the front, three storeys under a long hipped roof.
    p.append(part(s.box(29.0, 38.6, 15.5, 35.5), 0, 13.0))
    q = part(s.box(29.0, 38.6, 15.5, 35.5), 13.0, 16.0, 3.0, 'hipped')
    q[6] = 1
    p.append(q)
    # The building on Scott Street, four storeys of rubble, flat roof.
    p.append(part(s.box(0.0, 9.0, 19.5, 38.0), 0, 15.0))
    p.append(part(s.box(9.0, 13.0, 31.0, 37.5), 0, 15.0))
    # The courtyard, roofed in glass at the level of the second floor's top.
    p.append(part(s.box(9.0, 29.0, 15.5, 22.0), 0, 14.0))
    # The villa behind the courtyard, under a hipped roof.
    p.append(part(s.box(10.0, 28.0, 22.0, 31.0), 0, 9.5))
    p.append(part(s.box(10.0, 28.0, 22.0, 31.0), 9.5, 12.5, 3.0, 'hipped'))
    # The low range along the back of the block.
    p.append(part(s.box(13.0, 29.0, 31.0, 37.5), 0, 8.0))
    # Its mark: the Sauchiehall Street front, end pavilions with acroteria and block pediments, the eaves gallery's
    # squat columns between them, windows below, shops at the foot.
    mark = ['#.........#',
            '##.......##',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Sauchiehall Street to the south-east of the corner, looking north-north-west at the front and the corner.
    return {'o': [OUTLINE], 'p': p, 'v': 345, 'g': mark}
