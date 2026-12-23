"""Nasher Sculpture Center, 2001 Flora Street, Dallas (Renzo Piano Building Workshop, opened 2003).

The building only, not the garden behind it. Sources: the Renzo Piano Building Workshop project page (five identical
parallel pavilions between travertine walls, glass ends, five glass vaults on thin steel beams, about 5,000 m² on two
levels, the lower one under ground), the Nasher's own description (six travertine walls dividing five equal bays),
a photograph of the Flora Street side (Wikimedia Commons, "Nasher Sculpture Center Dallas.jpg", the wall ends against
people and traffic lights), and OpenStreetMap's footprint (way 31265439, height 7 m), whose rectangle, about 52.4 m
along Flora Street by 45.5 m deep, is taken as it is. Estimated: the walls' height (6.3 m, from the photograph), their
thickness (1 m), the vaults' crown (7.6 m), how far the glass ends are set back between the walls (2 m garden side,
1.5 m street side). Not drawn: the aluminium sunscreen over the glass (it lies on the vaults), the lower level.

`along` runs north-east with Flora Street, from the Harwood Street end; `out` runs south-east, toward Flora Street
(the frame is set at bearing 45): out = -22.5 is the garden front, out = 23 the street front.
The walls run across, from the street to the garden, as the pavilions do.
"""


def draw(h):
    s = h.site(45, 32.78824, -96.80015)
    part = h.part
    a0, a1 = -26.2, 26.2           # the footprint's ends along Flora Street
    g, st = -22.5, 23.0            # the garden front and the street front
    bay = (a1 - a0) / 5
    t = 1.0                        # wall thickness
    top, crown = 6.3, 7.6
    p = []
    # Six travertine walls, the full depth of the building.
    for i in range(6):
        c = a0 + i * bay
        lo, hi = max(a0, c - t / 2), min(a1, c + t / 2)
        if i == 0:
            lo, hi = a0, a0 + t
        if i == 5:
            lo, hi = a1 - t, a1
        p.append(part(s.box(lo, hi, g, st), 0, top))
    for i in range(5):
        lo = a0 + i * bay + t / 2 if i else a0 + t
        hi = a0 + (i + 1) * bay - t / 2 if i < 4 else a1 - t
        # The pavilion between two walls, its glass ends set back from the walls' noses.
        p.append(part(s.box(lo, hi, g + 2.0, st - 1.5), 0, top - 0.3))
        # Its glass vault, running the pavilion's length and out to the walls' ends as a canopy.
        p.append(part(s.box(lo - 0.3, hi + 0.3, g - 0.6, st + 0.4), top - 0.3, crown, crown - top + 0.3, 'round'))
    o = s.box(a0, a1, g, st)
    # The garden front: five vaults on six walls.
    mark = ['.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the garden, as in most photographs: the camera looks south-east at the glass ends.
    return {'o': [o], 'p': p, 'v': 135, 'g': mark}
