"""Kunstmuseum Liechtenstein, Städtle 32, Vaduz (Morger & Degelo with Christian Kerez, built 1998 to 2000, opened
November 2000).

The museum is one closed box clad in polished black basalt concrete, with a flat roof and no projections. Glazed
strips cut into it at street level: the foyer at the Städtle (east) end and a shop window on the north side. They sit
flush with the wall, so the model is the box alone. The white cube of the Hilti Art Foundation (Morger + Dettli, 2015)
stands just south-east of it. German Wikipedia says it "steht frei" beside the main building, and visitors reach it
through the museum's foyer. OpenStreetMap maps it as a separate building (way 243055634) 1 to 3 m from the box. It is
not joined above ground, so it is not drawn here.

Sources: OpenStreetMap way 28712148 "Kunstmuseum Liechtenstein" (wikidata Q1792561), a rectangle 59.5 m by 24.5 m on
an east-west axis with no height. Baunetz Wissen publishes the size as about 60 m long, just under 25 m wide and 12 m
high, which matches the mapped outline. The outline is the way's four corners; its four mid-side nodes are dropped.
Photographs seen: Wikimedia Commons "KML HAF aussen vom Staedtle Barbara Buehler" (the east end, with the cube
behind) and "Kunstmuseum Liechtenstein (Vaduz, 2018)" (from the north-east corner).
Published: length, width and height. The roof is drawn level at 12 m all over, as the photographs show it.

Frame: none is needed. The outline and the one part use OpenStreetMap's corners as [lon, lat].
"""

OUTLINE = [
    [9.5217242, 47.1396136], [9.5217145, 47.1393929], [9.5224991, 47.1393789], [9.522507, 47.1395992],
    [9.5217242, 47.1396136],
]


def draw(h):
    ring = [[round(x, 7), round(y, 7)] for x, y in OUTLINE]
    return {
        'o': [ring],
        'p': [h.part(ring, 0, 12)],
        # The museum is seen from the Städtle, at its north-east corner, looking south-west.
        'v': 235,
        'g': [
            '...........',
            '...........',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '###########',
            '#....######',
            '#....######',
            '...........',
        ],
    }
