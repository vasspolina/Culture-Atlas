"""Yekaterinburg Museum of Fine Arts, main building, 5 Voevodina Street, on the right bank of the Iset by the
Plotinka, the dam of the City Pond (built in the 1730s and early 1740s as the hospital and mint of the Yekaterinburg
ironworks, four wings round a court; the west wing raised by a storey in 1867; rebuilt for the museum in the 1970s
and 1980s, when the court was roofed over and closed towards the embankment with a glass wall, making the hall that
holds the Kasli cast-iron pavilion, set up there in 1986).

The record is the municipal museum, which holds this building whole (its other sites are branches elsewhere), so the
building is drawn. Sources: ru.wikipedia (history, the roofed court and the glass wall), Wikimedia Commons
"Yekaterinburg Museum of Fine Arts.jpg" (the river front from the footbridge: two low white end wings with green
hipped roofs on a granite plinth, the glass wall between them, and above it the hall's dark fascia, running almost
the full width of the building behind the wings) and "Gospital Ekaterinburgskogo zavoda.JPG" (the Voevodina Street
front: two storeys over a low ground floor, green hipped roof, a small gabled attic over the gate), and Esri World
Imagery (the flat dark roof of the court hall with two roof lights, filling the middle; green hipped roofs round
three sides; the south-east wing deeper than the north-east one).

Plan from the OpenStreetMap outline (way 38607182, "Voevodina 5", 2 levels), which matches the aerial view: about
51 by 49 m, with the glass wall recessed 6 m between the two end wings on the river side. No heights are published:
eaves at 9 m (10.5 m on the raised west wing), hipped roofs 3 to 3.5 m, the court hall's roof at 15 m, all
estimated from the river photograph and the storey counts; heights are from the embankment, the low side.

`along` runs east-north-east (bearing 80.4), along the north front towards the river; `out` runs south-south-east.
Voevodina Street is at along = -30, the river front at along = 21.4. The pin stands on the building.
"""


def draw(h):
    s = h.site(80.4, 56.83514, 60.60335)
    part = h.part
    W, E, N, S = -29.7, 21.4, -25.7, 23.4
    outline = s.ring([(W, S), (W, N), (E, N), (E, -15.0), (15.3, -15.0), (15.3, 7.9), (E, 7.9), (E, S)])
    p = []
    # The court hall, roofed in the 1980s: flat roof above the old wings, its dark fascia showing over them.
    p.append(part(s.box(-18.0, 15.3, -20.0, 18.0), 0, 12.5))
    p.append(part(s.box(-18.3, 15.6, -20.3, 18.3), 12.5, 15.0))
    # The two roof lights on the hall roof.
    p.append(part(s.box(-6.5, -1.5, -5.0, 4.0), 15.0, 15.8, 0.8, 'hipped'))
    p.append(part(s.box(-0.5, 4.5, -5.0, 4.0), 15.0, 15.8, 0.8, 'hipped'))
    # The west wing on Voevodina Street, raised in 1867, and the gabled attic over its gate.
    p.append(part(s.box(W, -17.5, N, S), 0, 14.0, 3.5, 'hipped'))
    p.append(part(s.box(W - 0.4, -23.0, -3.5, 3.5), 0, 13.6, 3.0, 'gabled'))
    # The north and south wings.
    p.append(part(s.box(-17.5, 13.0, N, -18.0), 0, 12.0, 3.0, 'hipped'))
    p.append(part(s.box(-17.5, 13.0, 16.0, S), 0, 12.0, 3.0, 'hipped'))
    # The end wings on the river, either side of the glass wall; the south one the deeper.
    p.append(part(s.box(13.0, E, N, -15.0), 0, 12.0, 3.0, 'hipped'))
    p.append(part(s.box(13.0, E, 7.9, S), 0, 12.5, 3.5, 'hipped'))
    g = [
        '...........',
        '.#########.',
        '.#########.',
        '...#.#.#...',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.......##',
        '###########',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 260, 'g': g}
