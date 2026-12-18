"""Reiss-Engelhorn-Museen, Museum Weltkulturen D5, Mannheim (Carlfried Mutschler, opened 1988; facade Erwin Bechtold).

The record's address is the Museum Weltkulturen in the block D5, opposite the Zeughaus (C5), and its pin falls inside
the D5 building, which OpenStreetMap names Reiss-Engelhorn-Museum (way 197559108, height 16 m, roof flat). That way's
outline is kept as `o`. The building is a stone-clad box about 52 by 48 m with a flat roof. Its known face looks
south-west across the street to the Zeughaus: pale stone panels over a grey stone plinth, cut by a tall glass bay whose
left edge sweeps down in a curve (Bechtold's "tear"), with the main entrance at the foot of the glass. The glass rises a
little above the stone parapet and carries the lettering. Left of the glass the stone mass overhangs a recessed,
glazed ground floor.

Sources: OpenStreetMap (outline, the 16 m height, and a 1 m recess in the south-west face at along 15.7 to 31.0, which
is where the glass bay stands); Wikimedia Commons photographs of the south-west front (REM-D5.jpg; "Mannheim
Reiss-Engelhorn-Museum Weltkulturen D5 20100809"; "Museum der Weltkulturen und Veteranendenkmal";
"Reiss-Engelhorn-Museum-Nord-MA"); Esri World Imagery for the roof, which is flat and largely covered in solar panels,
with a light square skylight a little north-east of the middle. Published: architect, facade designer, 1988. From
OpenStreetMap: plan and 16 m overall height. Estimated from the photographs: stone parapet 16 m, glass bay top 16.8 m,
ground-floor recess 3.6 m high and 2.5 m deep, skylight about 13 m square rising 1.5 m. The skylight's form (low glass
pyramid) is read from the aerial image and is a guess.

`along` runs south-east down the south-west front from the building's west corner; `out` runs square to it, positive
towards the street and the Zeughaus, so the building lies between out = 0 and out = -48.
"""


def draw(h):
    s = h.site(120.7, 49.4887759, 8.4616059)   # the west corner of the mapped outline
    part = h.part
    # The OpenStreetMap ring (way 197559108), in this frame.
    outline = [s.ring([(0, 0), (0, -19.2), (1, -19.2), (1, -28.1), (0, -28.1), (0, -48), (31.7, -48),
                       (31.7, -47.1), (50.7, -47.0), (50.7, -29.7), (51.7, -29.7), (51.6, 0), (31.0, 0),
                       (31.0, -1.0), (15.7, -1.0), (15.7, 0)])]
    p = []
    # Left of the glass: the recessed glazed ground floor, and the stone mass overhanging it.
    p.append(part(s.box(0, 15.7, -48, -2.5), 0, 3.6))
    p.append(part(s.box(0, 15.7, -48, 0), 3.6, 15.4))
    # The glass bay, set back 1 m, rising above the parapet where it carries the lettering.
    p.append(part(s.box(15.7, 31.0, -4, -1), 0, 16.8))
    p.append(part(s.box(15.7, 31.0, -48, -4), 0, 15.4))
    # Right of the glass: stone over a grey stone plinth, out to the south corner.
    p.append(part(s.box(31.0, 51.7, -29.7, 0), 0, 15.4))
    p.append(part(s.box(31.0, 50.7, -48, -29.7), 0, 15.4))
    # The stone parapet round the flat roof.
    w = 0.6
    p.append(part(s.box(0, 15.7, -w, 0), 15.4, 16))
    p.append(part(s.box(31.0, 51.7, -w, 0), 15.4, 16))
    p.append(part(s.box(0, 50.7, -48, -48 + w), 15.4, 16))
    p.append(part(s.box(0, w, -48, 0), 15.4, 16))
    p.append(part(s.box(51.7 - w, 51.7, -29.7, 0), 15.4, 16))
    p.append(part(s.box(50.7 - w, 50.7, -48, -29.7), 15.4, 16))
    # The square skylight north-east of the middle of the roof.
    p.append(part(s.box(18.5, 31.5, -37.5, -24.5), 15.4, 16.9, 1.5, 'pyramidal'))
    # Its mark: the stone front with the glass "tear" swept out of it.
    mark = ['###########',
            '####....###',
            '###.....###',
            '##......###',
            '#.......###',
            '#.......###',
            '###########']
    # The south-west front, seen from the Zeughaus side, looking north-east.
    return {'o': outline, 'p': p, 'v': 31, 'g': mark}
