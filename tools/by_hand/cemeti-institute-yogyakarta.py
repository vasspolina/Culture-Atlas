"""Cemeti - Institute for Art and Society, Jl. D.I. Panjaitan 41, Mantrijeron, Yogyakarta (gallery buildings by Eko
Agus Prawoto, built 1997-1999, opened April 1999 when Cemeti moved here from Ngadisuryan).

The record is an organisation, but it has a building of its own at this address. OpenStreetMap's node 3229569961 named
"Cemeti - Institute for Art and Society" stands in the gravel forecourt between the street and the buildings, and it
carries Wikidata Q115156839, whose coordinates fall within 15 m of it. What stands here, seen from the street: a low
Javanese house set back behind trees, white walls under a steep hipped roof of orange clay tiles (limasan), with its
front recessed under the eaves. Behind it, to the south-east, the white exhibition hall rises above it: a tall,
narrow room with a corrugated pitched roof and a strip of skylight along one side.

Sources: the photograph of the street front on cemeti.art/about ("update-about-image-cemeti"), an interior photograph
of the hall (whatsnewindonesia.com, "Cemeti-Art-House"), the Esri World Imagery aerial (zoom 19), and OpenStreetMap
ways 1151691731 (the orange-roofed house, about 7.3 by 12.4 m) and 611446082 (the hall, about 6.2 by 8.5 m), which
match the roofs on the aerial to about 1 m. The aerial shows the hall's roof reaching about 1 m further south than the
mapped outline; it is drawn to the aerial. Published: the architect and dates (ArtAsiaPacific, Dutch Culture). Estimated:
every height. The house's eaves stand about 2.6 m up and its ridge about 6.2 m, read from the street photograph. The
hall's walls are taken as 6 m with a ridge at 7.8 m: in the street photograph it stands well above the house's ridge.
A second, matching roof about 3 m further east (way 611446080) is not drawn: no source says it is Cemeti's.

Frame: h.site(5), at the pin: `along` runs north, 5 degrees east of north, with the street; `out` runs east, away from
the street, in metres.
"""


def draw(h):
    s = h.site(5)
    parts = []
    # Front house: walls set back under deep eaves, then a steep hipped tile roof over the whole footprint.
    parts.append(h.part(s.box(-3.8, 7.3, 2.8, 8.7), 0, 2.6))
    parts.append(h.part(s.box(-4.6, 8.1, 2.0, 9.4), 2.4, 6.2, 3.6, 'hipped'))
    # Exhibition hall behind it, to the south-east: tall white walls, pitched roof along its length.
    parts.append(h.part(s.box(-13.2, -4.0, 11.0, 17.2), 0, 6.0))
    parts.append(h.part(s.box(-13.4, -3.8, 10.8, 17.4), 6.0, 7.8, 1.8, 'gabled'))
    outline = [s.box(-4.6, 8.1, 2.0, 9.4), s.box(-13.4, -3.8, 10.8, 17.4)]
    return {
        'o': outline,
        'p': parts,
        'v': 95,
        'g': [
            '...........',
            '....###....',
            '..#######..',
            '.#########.',
            '###########',
            '.#.......#.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '###########',
        ],
    }
