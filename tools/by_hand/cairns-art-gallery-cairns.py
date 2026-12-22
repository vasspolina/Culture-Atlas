"""Cairns Art Gallery, the former Public Offices (Public Curator and State Government Insurance Office), 40 Abbott
Street at the corner of Shields Street, Cairns (Raymond Clare Nowland of the Queensland government architect's office,
opened 1936; converted to the city's gallery 1992 to 1995). Part of the Cairns Court House Complex on the Queensland
Heritage Register; the old Court House next door (38 Abbott Street) is a separate building and is not drawn here.

A two-storey Georgian Revival block of glazed brick with rendered quoins, on a corner: a square-ish corner section with
a symmetrical front to Abbott Street, whose middle is an Ionic distyle-in-antis portico under a pediment, and a
smaller, similar front with a narrower portico and pediment to Shields Street; behind it, a narrower east wing with a
two-storey columned verandah on its north and south sides. A hipped roof (now corrugated iron, once fibre-cement
tiles), with the two pediments standing out of it. The extension planned along Shields Street was never built.

Sources: the Wikipedia article on the Cairns Court House Complex (from the heritage register entry), and two
photographs on Wikimedia Commons: "Shields_Street,_Cairns,_2015_(02).JPG" (the corner from the Abbott and Shields
Street intersection, both porticoes and the wing's colonnade) and "Former_Cairns_Court_House,_2025,_02.jpg" (the
neighbour). Plan positions come from OpenStreetMap's outline (way 305861918, named Cairns Art Gallery), which matches
the photograph: the corner section 30.5 m along Abbott Street and 23.7 m along Shields Street, the wing set back
8 m from Shields Street. Published: two storeys and the plan arrangement. Estimated from the photograph: eaves at
9.5 m, the hipped roof ridge at 14 m, the pediments rising to 12.8 m, the porticoes 8.5 m wide on Abbott Street and
6 m on Shields Street, 3 m deep; the wing's core 12 m wide with a 3.2 to 3.5 m verandah each side, its ridge 12.5 m.

`along` runs north-east (bearing 52) along the Shields Street front from the Abbott Street corner; `out` runs
south-east along the Abbott Street front. The Abbott Street front faces south-west, at along = 0. The pin stands on
the building.
"""

EAVE = 9.5


def draw(h):
    s = h.site(52, -16.9212559, 145.777046)
    part = h.part
    outline = s.ring([(0.0, 0.0), (23.7, -0.4), (23.9, 8.3), (37.8, 8.1), (38.5, 26.5), (20.2, 27.0), (20.2, 29.6),
                      (0.1, 30.5)])
    p = []
    # The corner section's walls, leaving the two portico recesses open: Abbott Street (along 0..3, out 11..19.5)
    # and Shields Street (out 0..3, along 8.85..14.85).
    for box in [(0, 8.85, 0, 11), (8.85, 14.85, 3, 11), (14.85, 23.7, 0, 11), (3, 23.7, 11, 19.5), (0, 23.7, 19.5, 30.5)]:
        p.append(part(s.box(*box), 0, EAVE))
    # Over the porticoes: the entablature and first-floor balcony front.
    p.append(part(s.box(0, 3, 11, 19.5), 7.5, EAVE))
    p.append(part(s.box(8.85, 14.85, 0, 3), 7.5, EAVE))
    # The Ionic columns, two in each portico.
    for o in (13.6, 16.9):
        p.append(part(s.circle(0.8, o, 0.4, 12), 0, 7.5))
    for a in (10.85, 12.85):
        p.append(part(s.circle(a, 0.8, 0.35, 12), 0, 7.5))
    # The corner section's hipped roof.
    p.append(part(s.box(-0.3, 24.0, -0.3, 30.8), EAVE, 14.0, 4.5, 'hipped'))
    # The two pediments, their gables on the fronts, the back ends lost in the hipped roof.
    p.append(part(s.box(-0.4, 10.0, 10.8, 19.7), EAVE, 12.8, 3.3, 'gabled'))
    p.append(part(s.box(8.6, 15.1, -0.4, 9.0), EAVE, 12.4, 2.9, 'gabled'))
    # The east wing: the core under its own hipped roof, and the two-storey verandahs north and south.
    p.append(part(s.box(20.0, 38.2, 11.5, 23.5), 0, EAVE))
    p.append(part(s.box(20.0, 38.4, 11.3, 23.7), EAVE, 12.5, 3.0, 'hipped'))
    for o0, o1, oc in ((8.3, 11.5, 8.8), (23.5, 27.0, 26.5)):
        p.append(part(s.box(23.7, 38.2, o0, o1), 8.3, 9.0))
        for a in (24.2, 27.7, 31.2, 34.7, 37.7):
            p.append(part(s.circle(a, oc, 0.25, 10), 0, 8.3))
    return {
        'o': [outline],
        'p': p,
        'v': 75,
        'g': [
            ".....#.....",
            "...##.##...",
            ".#########.",
            "###########",
            "###.#.#.###",
            "###.#.#.###",
            "###.#.#.###",
            "###########",
        ],
    }
