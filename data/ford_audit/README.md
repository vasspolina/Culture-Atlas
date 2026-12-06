# Ford Foundation audit (6 December 2026)

The audit of every Ford-related record in Leaving It on the Table (`?funder=ford`), the evidence behind each correction,
and what is still not known. Built and applied by `tools/ford_audit.py`. The Ford entries as they were before the audit
are kept unchanged in `original/`.

User, 6 Dec 2026: "The objective is not to accumulate more connections, but to make every connection historically,
financially and institutionally precise." The same method waits for review before it is applied to any other funder.

## Files

| File | What it holds |
|---|---|
| `original/` | The Ford ledger entry, its candidate sentences and verdicts, the money-map nodes, the profile, the sender facts and every record sentence that says "Ford", as they were before the audit |
| `entities.json` | The bodies that carry the Ford name, kept apart, with the regional offices, intermediaries and programmes |
| `grants.json`, `grants.csv` | One row per grant: grantee's legal name, amount and amount type, dates, status, kind of support, restriction, channel, source, confidence and what is not known |
| `relationships.json` | The directed, dated, typed network (152 nodes, 199 edges) |
| `evidence_register.csv` | One row per source read, with what it supports and how it was read |
| `stats.json` | Counts and totals computed from `grants.json` |
| `record_changes.json` | Every change to `institutions.json` and the review files, before and after |

## 1. What the audit found

**One funder that was two.** The ledger's funder was named "Ford Foundation and Ford Motor", kind `family`, and matched
"Ford Motor" and "Ford Fund" as well as the foundation. No record ties Ford Motor Company or its Ford Motor Company Fund to
a space, so every one of the 35 ties was in fact the foundation's. But the funder record showed the Ford Motor Company Civic
Action Fund's 2023-24 political giving ($170,500) as the foundation's own. That fund is the company's PAC, and a private
foundation cannot make such gifts. The figure is gone, the funder is now "Ford Foundation", kind `found`, and only the
foundation's names (Ford Foundation, Fundación Ford, Fondation Ford, Fundação Ford) match.

**The origin of the money and its source today.** The sender line now separates the two: the endowment was built on Ford
Motor shares, sold from the 1956 public offering to 1974 (the profile said 1955), and grants are now paid from the
returns on the invested endowment. Scale is the 2024 Form 990-PF: total assets $17,484,692,219 and $770,674,415 in grants
paid (the 2023 figures stay in the evidence register).

**A pooled grant counted as Ford's own.** El Museo del Barrio's $4 million was announced as an America's Cultural Treasures
grant "from the Ford Foundation and partners". It is now said that way, Ford's own share is listed as not known, and the
sum is kept out of Ford's totals. The same initiative's grants are unrestricted, so no exhibition is tied to them.

**An initiative's grant credited to the initiative.** The McNay's $650,000 was described as a grant of the
four-foundation Leadership in Art Museums initiative that Ford "co-funds". Ford's own database shows the grant is
Ford's: $400,000 in March 2023 and $250,000 more in May 2024, for a Curator of Latinx Art. The reverse holds at the ICA
Boston: it lists Ford as a supporter of the programme, but each funder paid its own grantees, and nothing shows the
ICA's post was Ford's. Its tie now says only what the ICA lists.

**An aggregate shown as a single gift.** The funder record's "largest gift" was BAM's $5.4 million, which is Impala's
total of IRS-reported Ford grants over unstated years. The largest single culture grant found is $2,000,000 to the Studio
Museum in Harlem for a professional development programme.

**A historical grant overstated.** "Created the artists-in-Berlin programme in 1963 with an initial donation of three
million US dollars" was not right: the $3 million paid for a three-year programme for West Berlin's culture and
education, of which $590,000 paid for the residencies. The DAAD took them over in 1965. The tie is now marked ended.

**The Ford Foundation set under flags it has nothing to do with.** Three records repeated their funding list in the
field that should say why they are flagged, so the money map set the foundation inside SFMOMA's "Epstein-linked" note,
the Venice Biennale's "Protest or boycott" note and LUM's "State censorship" note. Each now gives the flag's reason,
taken from the record's own watch line.

**A foundation drawn as a company.** Ten money-map nodes read bare "Ford" and typed it `corp`. The nine funding lines
behind them, each of which the record's own detail line shows is the foundation, now name it. All 23 Ford nodes are now
`found`.

**A funder that never paid.** National Museum Lagos showed Ford as a funder ("A Ford Foundation refit stalled"). The
only evidence is a ministry statement in 2013 that a memorandum was about to be signed. Ford's 2017 grant of $600,000
went to the Lagos State Government for a different museum, which the record already says is not related. The funding
line no longer names Ford, and the funder link is removed. The details keep the 2013 report.

**Wrong or stale figures on the map.** CIC's "$775,000" was cut at its comma into "$775" (written as US$775K now; the
splitter is a general bug, reported below and not fixed here). The money maps said Ford was "named on 8 atlas records";
it is now the count of spaces with a documented, direct Ford tie (40).

**Funding through another body drawn as direct.** The Finca Vigía tie is money to a US support foundation, not to the
Cuban museum. Three more grants went through a third party: Triangle Arts Trust (a South Asian artists' network of
which Khoj, Britto and Vasl are members), the Cultural Association Sweden-Egypt (for CIC) and the Foundation for Detroit's
Future (the $125 million Grand Bargain, paid into Detroit's pension systems). These ties now carry `via`; the map draws
them as dotted lines, the record says no onward payment is documented, and they are left out of every total.

**Claims kept, with their gaps named.** Britto and Vasl name Ford as a partner or past funder, but no grant to either
is in Ford's database since 2006. PICA lists the Ford Foundation beside the unrelated Ford Family Foundation of Oregon,
which IRS-based listings show as the larger PICA funder. Blanton's report lists "the Ford Foundation with the Austin City
Art Fund" in one band without the split. FOKAL's one grant found ($1 million) is for rural humanitarian work, not its
cultural centre. Each of these now says so.

**Reviews never done.** Thirteen Ford candidate sentences had no verdict, and three were parked from an earlier
rewording. All are settled (`record_changes.json`, `review`).

## 2. How the grants were read

The Ford Foundation grants database asks for a human check before it loads, both for automated fetches and in a
browser session, and it publishes no download. Each grant was therefore read from its own page as the search index holds
it: the grant number, grantee's legal name, purpose, total amount, approval month and dates where the index shows them.
Every row says `read_via: "search index of the grant page"`. A field the index did not show is `null` and named in
`unknown`; it is never guessed. The awarding office is `null` on every row: the index cuts the page before that field,
and no grant is assumed to come from New York.

Amounts are the database's "Total Amount", the sum approved with any increases: `amount_type: "awarded"`. What was
paid is not known for any grant.

Source order followed the brief: the grants database and Form 990-PF first, then recipients' own reports and
announcements, then independent reporting, then Wikipedia (used only where nothing else was found, and marked `low`).

## 3. Before and after

| | Before | After |
|---|---|---|
| Funder | "Ford Foundation and Ford Motor", `family` | "Ford Foundation", `found`; the company, its fund, its PAC, the family and the Oregon Ford Family Foundation listed apart in `entities.json` |
| Political giving on the foundation's record | $170,500 (the company's PAC) | none |
| Ledger entries | 35 on 32 spaces | 122 on 42 spaces: 83 grant entries from the database, 39 record entries |
| Spaces reached only through another body | not marked | 2 (Finca Vigía, Detroit Institute of Arts), drawn dotted; 2 more grants via a third party sit beside direct grants (Khoj, CIC) |
| Entries with an amount | 9, three of them aggregates, bands or pooled | 56 database grants with an amount; pooled, aggregate and secondary sums kept apart |
| Grants with purpose class, restriction and channel (dates where shown) | 0 | 80 |
| Candidate sentences with no verdict | 13, plus 3 parked | 0 |
| Money-map Ford nodes typed as a company | 10 of 26 | 0 of 23 |
| Ford named under an unrelated flag | 3 records | 0 |
| National Museum Lagos shown as Ford-funded | yes | no |

Documented totals (`stats.json`): 79 culture grants from the database to 29 legal grantees at 28 spaces, $15,585,334
awarded where the amount is shown, 23 grants with no amount shown, median $200,000. By country: USA 38 grants
($10,410,000 shown), Egypt 11 ($1,819,000), Nigeria 8 ($300,000 shown, six without an amount), El Salvador 6
($1,020,000), Palestine 4 ($680,000). By kind of support: programmes 22, general support 17, institutional 11,
exhibitions 10, education 6, buildings and spaces 5, festivals 5, research 2, acquisitions 1. Restriction: 62 tied to a
stated purpose, 15 unrestricted, 11 not shown.

Funding dependence is not computed: no recipient income for the matching years was gathered.

## 4. The network

`relationships.json` holds the foundation, the historical source of its wealth, its headquarters, its ten regional
offices, four programmes, six intermediaries, the recipients, one funded project per grant and one person in a
documented role (Darren Walker, accepting the Studio Museum's award as president in 2016). Every edge has a type, a
direction, a period, a source and a verification status. Financial edges run from the foundation to a space only for a
direct grant. An intermediary has a financial edge from the foundation and a programme edge on to the space marked
`undocumented_transfer`. The Studio Museum's award runs from the museum to the foundation. Shared funding between two
spaces is never an edge.

## 5. Unresolved questions and missing data

1. **The database read in full.** Someone with the database open should confirm the 80 grants, fill the amounts and
   dates the index cut (23 amounts, about 40 date ranges) and add the awarding office for each. It would also show
   grants this audit did not search for.
2. **Grants before 2006.** The database starts in 2006. Ford's annual reports (1950-2012) and the Rockefeller Archive
   Center hold the rest. The Kennedy Center's $5 million (year unknown), the DAAD programme of 1963 and Ailey's 1990
   grant rest on Wikipedia or a newspaper; the 1963 annual report (p. 49) is the primary source to read.
3. **America's Cultural Treasures.** Ford's share of each pooled grant, and whether IAIA's $1,605,000 Social Bond grant
   (2021 to 2024) and El Museo's grant no. 139015 are the initiative's.
4. **Onward payments.** Whether Triangle Arts Trust passed Ford money to Khoj, Britto or Vasl, and whether CASE passed
   it to CIC in full.
5. **Recipients with no grant found.** Britto, Vasl, PICA, the Louvre, MOCA Tucson, Khalil Sakakini, the Bibliotheca
   Alexandrina and LUM name Ford, but no grant to them was found in the database. A missing grant is not evidence
   that none was made.
6. **Recipient accounts.** Paid amounts, and income for the matching years, so that dependence could be computed.
7. **Governance.** No board seat between the foundation and a recipient was researched. The Ford family's exit from
   the board (1976) needs a primary source before it is added.
8. **The money-map comma bug.** `tools/build_money_maps.py` splits funding lines at every comma, so any amount written
   with thousands separators loses its tail on every funder's map. Worth fixing on its own, once reviewed.
9. **About 70 stale verdicts of other funders** (Lauder's among them) are hidden by the committed candidates file;
   `tools/rekey_influence_review.py` is the tool to settle them.

## 6. Validation

- `node --test tests/*.test.mjs`: 128 pass, 0 fail.
- Every ledger entry has a source; every grant row has its grant page.
- Totals in `stats.json` are computed from `grants.json` by the same tool; the funder record recomputes its own in
  the browser from the same grant entries (direct, culture, each grant once).
- Historical and active grants: a grant's `status` is `historical` when its end date has passed, `unknown` when no end
  date is shown. None is marked active, because no end date shown runs past December 2026.
- Other funders: their ledger entries are unchanged apart from four verdicts re-keyed to the reworded lines (Bloomberg,
  Bank of America, Walton family and Banco Popular, same summaries) and one drop removed with SFMOMA's old flag line.
