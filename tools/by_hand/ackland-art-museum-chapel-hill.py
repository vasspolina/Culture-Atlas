"""Ackland Art Museum, 101 South Columbia Street, Chapel Hill, at the northern edge of the UNC campus (Eggers and
Higgins of New York, Georgian revival in red brick; dedicated 20 September 1958 as the William Hayes Ackland Memorial
Art Center, which also housed the art department).

Two brick wings with hipped slate roofs: the gallery wing along South Columbia Street, a tall single storey with a
blank brick front under a dentilled cornice where the museum's name is lettered (the entrance side), and the old art
department wing running east-north-east from its north half, two storeys of sash windows with a pedimented centre
bay and chimneys on its north front. Behind them to the south-east stands the Hanes Art Center (1983, flat roof with
saw-tooth skylights), a separate building not drawn here. The planned expansion announced in 2026 is not built and
not drawn.

Sources: the OpenStreetMap outline (way 44342484, named Ackland Art Museum, from the Town of Chapel Hill's data),
which matches the two roofs on Esri World Imagery; a ca. 1960s photograph from the north-east (UNC A to Z) showing the
two-storey wing with its central pediment and chimneys and the gallery wing's hipped roof and blank end wall with an
arched niche; the Wikimedia Commons photograph of the lettered front ("Ackland Art Museum.jpg"). Published: architect,
date. Estimated from the photographs: gallery wing eaves 8.5 m, office wing eaves 9.5 m, both roofs about 4.5 m high,
chimneys 15.5 m. Plan positions are the mapped outline's, squared.

`along` runs east-north-east (bearing 65), along the office wing; `out` runs south-south-east, along South Columbia
Street, so the street front is at along = -20 and the north front of the office wing at out = -11.4. The origin is
the pin, which stands on the building where the two wings meet.
"""


def draw(h):
    s = h.site(65)
    part = h.part
    outline = s.ring([
        (-19.8, 20.0), (-20.0, -22.7), (-0.6, -22.8), (-0.5, -11.2), (33.7, -11.4), (33.8, 9.3), (1.7, 9.4),
        (1.7, 7.3), (-1.6, 7.3), (-1.5, 19.9)])
    p = []
    # The gallery wing on South Columbia Street: one tall storey, hipped roof.
    p.append(part(s.box(-20.0, -0.8, -22.8, 20.0), 0, 13.0, 4.5, 'hipped'))
    # The office (old art department) wing: two storeys, hipped roof.
    p.append(part(s.box(-1.0, 33.8, -11.4, 9.3), 0, 14.0, 4.5, 'hipped'))
    # The pedimented centre bay on its north front.
    p.append(part(s.box(12.6, 20.6, -11.8, -3.0), 0, 13.2, 3.7, 'gabled'))
    # The small link at the south-east corner of the gallery wing.
    p.append(part(s.box(-1.6, 1.7, 7.3, 9.4), 0, 4.0))
    # Chimneys.
    p.append(part(s.box(9.0, 11.4, -1.6, -0.4), 9.5, 15.5))
    p.append(part(s.box(27.5, 29.9, -1.6, -0.4), 9.5, 15.5))
    return {
        'o': [outline],
        'p': p,
        'v': 65,
        'g': [
            '...........',
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.........#',
            '#.........#',
            '#....#....#',
            '#...###...#',
            '#...#.#...#',
            '###########',
        ],
    }
