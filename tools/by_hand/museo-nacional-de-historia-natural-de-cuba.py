"""Museo Nacional de Historia Natural de Cuba: Obispo 61, corner of Oficios, on the south side of the Plaza de Armas,
Old Havana, in a building that English Wikipedia and a Commons caption call a former United States embassy (no
architect or date found). A pale stone block of four storeys facing the plaza: a ground-floor portal of five round
arches on square piers, open at its west end onto Oficios; a cast-iron balcony the width of the front; a tall storey of
large framed windows; a storey of round-arched windows; a deep cornice; and above it an attic storey of small windows
under a parapet, set a little back.

Sources: the record (museum site, Spanish and English Wikipedia); OpenStreetMap way 36735024 ("Museo Nacional de
Historia Natural", Obispo 61, roof orange), whose outline is kept as it is; the Commons photographs "Museo Nacional de
Historia Natural Cubana" (the whole front from the plaza) and "Natural History Museum, Former American Embassy"
(along the portal); and Esri aerial imagery, which leans: it shows a flat orange-tiled roof over the front range, the
whole range along Oficios and a strip along the back, a dark light-well at the north-east where the outline is
notched, and grey lower roofs over the east middle part.
Published: the address, the former embassy. From the photographs: five arches, fifteen window bays, four storeys with
the attic. Estimated: every height (balcony 7.0 m, cornice 16.8 m, attic to 20.8 m, the grey east part 16 m), the
portal's depth (4 m), and where the attic and the lower east part divide (from the leaning aerial image).
The neighbour to the east (Obispo 59, the Biblioteca Provincial) is a separate building and is not drawn here.
`along` runs east-north-east along the plaza front from its west corner (bearing 72.7) and `out` south-south-east into
the building; the Oficios side leans 4 degrees off square (its line is a = 0.067 o).
"""

RING = [[-82.3493629, 23.1394327], [-82.349511, 23.1397842], [-82.3492088, 23.139871], [-82.3491983, 23.1398441],
        [-82.3491774, 23.1398516], [-82.3491586, 23.1397886], [-82.3492342, 23.1397618], [-82.3492058, 23.1396975],
        [-82.3491468, 23.1397164], [-82.349134, 23.139672], [-82.3490951, 23.1395643], [-82.349143, 23.1395583],
        [-82.349116, 23.1394955], [-82.3493629, 23.1394327]]


def clip(poly, keep):
    """Sutherland-Hodgman: the part of a polygon (list of (along, out)) where keep(point) >= 0, keep linear."""
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        ka, kb = keep(a), keep(b)
        if ka >= 0:
            out.append(a)
        if (ka >= 0) != (kb >= 0):
            t = ka / (ka - kb)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def draw(h):
    s = h.site(72.7, RING[1][1], RING[1][0])
    part = h.part
    plot = [s.of(p) for p in RING[:-1]]

    def band(o0, o1, a0=-99, a1=99, west=0.0):
        """The plot between out o0..o1 and along a0..a1, kept `west` metres in from the Oficios side."""
        q = clip(plot, lambda p: p[1] - o0)
        q = clip(q, lambda p: o1 - p[1])
        q = clip(q, lambda p: p[0] - a0)
        q = clip(q, lambda p: a1 - p[0])
        if west:
            q = clip(q, lambda p: p[0] - 0.067 * p[1] - west)
        return s.ring(q)

    p = []
    # The portal: six square piers carrying five round arches, the floor above at 7 m; the last arch opens on Oficios.
    for a in (0.6, 6.9, 13.2, 19.5, 25.8, 31.8):
        p.append(part(s.box(a - 0.6, a + 0.6, 0.0, 1.0), 0, 5.6))
    p.append(part(s.box(0.0, 1.2, 3.0, 4.0), 0, 5.6))
    # The front over the portal: arch heads and spandrels, then the three upper storeys to the cornice.
    p.append(part(band(0, 4), 5.6, 16.8))
    # The cast-iron balcony along the whole front.
    p.append(part(s.box(0.0, 32.4, -0.8, 0.0), 7.0, 7.3))
    # The front range behind the portal, from the ground (the small bump at its east end is the join with No. 59).
    p.append(part(band(4, 10.3), 0, 16.8))
    # The range along Oficios, the full depth of the plot, west of the light-well and the lower east part.
    p.append(part(band(10.3, 36, -99, 22), 0, 16.8))
    # The back strip along the south side.
    p.append(part(band(36, 43), 0, 16.8))
    # The east middle part under grey roofs, a little lower; the light-well north of it stays open.
    p.append(part(band(18.5, 36, 22, 99), 0, 16.0))
    # The cornice, projecting over the front and the Oficios side.
    p.append(part(s.box(-0.6, 33.0, -0.6, 0.0), 16.8, 17.6))
    p.append(part(s.ring([(-0.6, -0.6), (0.0, 0.0), (2.8, 41.9), (2.2, 41.9)]), 16.8, 17.6))
    # The attic storey under the orange-tiled roof, set back 0.8 m from the front and the Oficios side.
    p.append(part(band(0.8, 10.3, -99, 32.0, 0.8), 16.8, 20.8))
    p.append(part(band(10.3, 36, -99, 22, 0.8), 16.8, 20.8))
    p.append(part(band(36, 43, -99, 29, 0.8), 16.8, 20.8))
    # Its mark: the attic, the cornice, the arched windows, the tall windows, the balcony, the five arches of the portal.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the Plaza de Armas, looking south-south-east at the front.
    return {'o': [RING], 'p': p, 'v': 163, 'g': mark}
