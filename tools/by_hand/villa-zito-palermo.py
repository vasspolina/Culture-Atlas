"""Villa Zito, Via Libertà 52, Palermo: a long three-storey villa behind a garden, an open loggia with a terrace at its south end, a two-storey bay at the north.

Plan and heights measured: Sicily's 1:10,000 technical map (outline with the level of each eaves line, map.sitr.regione.sicilia.it) less the region's terrain model
at the garden (17.35 m above sea): main block 20.6, back wing 20.4, south-west block 16.5, south terrace 13.8. The count agrees with a square-on photograph of the
front (52 m long, so 20 to 21 m high). The north bay's outline is OpenStreetMap's (it meets the region's outline), its height read from photographs: level with the terrace.
Estimated: the roof's rise (1.9 m), the loggia's floor (7.4 with its parapet, from the front photograph's storey lines), the swell of the ground floor at the south corner.
Photographs seen: the front (palermoviva.it, panormita.it), from the air at both ends (palermotoday.it, immobiliare.it), the south loggia (whichmuseum.com), the north corner (fondazionechiazzese.it).
OpenStreetMap's outline of the villa is 6 m short at the north end.

Frame: h.site(73, 38.134476, 13.349109): `along` points from the villa to Via Libertà (the front faces it), `out` runs south along the street.
"""


def draw(h):
    s = h.site(73, 38.134476, 13.349109)
    bay = [(-21.7, -20.6), (-19.5, -24.4), (-14.6, -25.3), (-12.8, -24), (-12.1, -20.6)]
    foot = [(-24.3, 31.6), (-10.4, 31.6), (-9.5, 32.6), (-9.1, 34.2), (-9.4, 35.8), (-10.3, 37.2), (-24.3, 37.2)]
    back = h.part(s.box(-29.6, -24.4, -1.6, 11.5), 0, 21, .6, 'skillion')     # back wing, falling away from the villa
    back[5] = 253
    return {
        'o': [s.ring([(-24.4, -20.6), *bay, (-10.4, -20.6), *foot[1:-1], (-32.5, 37.2), (-32.5, 31.6), (-24.4, 31.6), (-24.4, 11.5), (-29.6, 11.5), (-29.6, -1.6), (-24.4, -1.6)])],
        'p': [
            h.part(s.box(-24.4, -10.4, -20.6, 31.6), 0, 20.6),                        # main block to its parapet
            h.part(s.box(-23.4, -11.4, -19.6, 30.6), 20.6, 22.5, 1.9, 'hipped'),      # its roof
            back,
            h.part(s.box(-32.5, -24.3, 31.6, 37.2), 0, 17.9, 1.4, 'hipped'),          # south-west block
            h.part(s.ring(foot), 0, 7.4),                                             # ground floor under the loggia
            h.part(s.box(-24.3, -10.4, 31.6, 37.2), 12.6, 13.8),                      # terrace over the loggia
            *[h.part(s.box(a, a + .7, 36.4, 37.1), 7.4, 12.6) for a in (-11.2, -15.6, -20)],
            h.part(s.ring(bay), 0, 13.8),                                             # north bay
        ],
        'v': 270,
        'g': ['.#########.',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########'],
    }
