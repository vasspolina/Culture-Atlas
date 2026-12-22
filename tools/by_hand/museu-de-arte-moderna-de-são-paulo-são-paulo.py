"""Museu de Arte Moderna de Sao Paulo (MAM), Parque Ibirapuera: the museum has no building of its own. It occupies an
enclosed stretch of the Marquise, the free-form concrete canopy that links the park's pavilions (Oscar Niemeyer and
team, for the city's IV Centenary, 1954). The stretch was first walled in for the museum in the late 1960s; Lina Bo Bardi
(with Andre Vainer and Marcelo Ferraz) rebuilt it in 1982-83 behind a long glass wall facing the sculpture garden,
set back under the canopy edge so the slab still reads as one. By the organisation rule only the part it occupies is
drawn: the enclosure and the canopy over it, in the wedge of the Marquise that runs south-east from the wide part of
the canopy towards the Bienal pavilion, between the Oca and the Bienal. The rest of the Marquise is not drawn.

Sources: OpenStreetMap node 2812210894 (MAM, wikidata Q1581634, which is the pin) and the Marquise, relation 2738162
(outer way 176499522, height 5.28 m); Esri World Imagery at zoom 19 (the wedge, the roof patched and gridded over the
enclosed part, the lawn and paths of the sculpture garden to the north-east); Wikimedia Commons photographs
"Museu de Arte Moderna, Sao Paulo - Fachada.jpg" (the glass wall under the curved canopy edge, seen from the garden),
"MAM (Museu de Arte Moderna) - Parque do Ibirapuera - panoramio.jpg" (along the glass wall, with the row of round
columns between it and the edge, the Jardim de Esculturas sign on the lawn) and "MAM-SP 01.JPG" (the entrance).
MAM's own pages give the 1982-83 dates and architects.
Published: the canopy outline and its height (OpenStreetMap). Estimated: where the enclosure starts and ends along
the wedge (from the gridded roof in the aerial view: about 112 m, leaving the narrow tip at the Bienal open); the
canopy 1 m thick with its top at 5.28 m; the glass wall set 7 m inside the garden edge and the solid west wall 1.5 m
inside the car-park edge; the columns under the overhang 4 m inside the edge, about 11 m apart.
`along` runs south-east (bearing 137) down the wedge towards the Bienal, with 0 at the pin; `out` runs south-west,
towards the car park: the garden (north-east) edge is the curve at negative out, the car-park edge the near-straight
line at positive out. Edge points are OpenStreetMap's, read into this frame.
"""

# The Marquise's two edges over this stretch, as (along, out), from OpenStreetMap way 176499522.
GARDEN = [(-86.8, -4.3), (-72.0, -12.4), (-64.8, -16.6), (-59.9, -18.6), (-55.6, -20.0), (-51.2, -21.1),
          (-46.8, -21.8), (-42.3, -22.3), (-37.8, -22.3), (-33.3, -22.1), (-31.0, -21.8), (-18.3, -19.3),
          (27.6, -9.5), (70.5, -0.6)]
PARK = [(-89.1, 27.1), (-83.3, 25.8), (-56.1, 21.0), (-9.8, 16.0), (30.2, 12.9), (69.6, 9.9)]


def edge(pts, a):
    for (a0, o0), (a1, o1) in zip(pts, pts[1:]):
        if a0 <= a <= a1:
            return o0 + (o1 - o0) * (a - a0) / (a1 - a0)
    raise ValueError(a)


def band(a0, a1, garden_in, park_in, step=4.0):
    """The canopy between along a0 and a1, each edge pulled in by the given distance."""
    n = max(2, int((a1 - a0) / step) + 1)
    xs = [a0 + (a1 - a0) * i / (n - 1) for i in range(n)]
    return [(a, edge(GARDEN, a) + garden_in) for a in xs] + [(a, edge(PARK, a) - park_in) for a in reversed(xs)]


def draw(h):
    s = h.site(137.0, -23.588016, -46.655484)
    part = h.part
    A0, A1 = -72.0, 40.0          # the enclosed stretch
    p = []
    # The museum: glass to the garden, set back under the canopy; solid wall to the car park.
    p.append(part(s.ring(band(A0, A1, 7.0, 1.5)), 0, 4.28))
    # The round columns under the garden overhang.
    a = A0 + 4.0
    while a < A1 - 2.0:
        p.append(part(s.circle(a, edge(GARDEN, a) + 4.0, 0.4, 12), 0, 4.28))
        a += 11.0
    # The canopy over it, running a few metres past each end of the enclosure.
    p.append(part(s.ring(band(A0 - 4.0, A1 + 4.0, 0.0, 0.0)), 4.28, 5.28))
    # The ground the museum covers.
    o = s.ring(band(A0, A1, 7.0, 1.5))
    # Its mark: the thin canopy slab on round columns over the long glass wall.
    mark = ['###########',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#',
            '.#..#..#..#',
            '.#..#..#..#',
            '###########']
    # From the sculpture garden, looking south-west at the glass wall under the canopy's curved edge.
    return {'o': [o], 'p': p, 'v': 227, 'g': mark}
