# seq-flowcell-review: sequencer colour figures, flow cell pages, reading list

Date 2026-12-17. Branch `review/sequencers-flowcells-2026-12-17` (off `fix/codex-review-high-medium`). Nothing is pushed.

## Goal

1. Review the colour figures on the sequencer pages (Illumina, AVITI): is the animation right and is the information right. Codex (GPT-6.3 Astra) reviews; confirmed suggestions are applied.
2. Today's pages: Illumina flow cell, AVITI flow cell, Nanopore flow cell (including the flow cell check) and flow cell wash: same check, same fixes.
3. A reading list of research literature and manufacturer documents for these pages, each entry with a link that was opened and checked.

Reading of the request: "color-figures-sequencer" is taken to mean the colour (fluorescence channel) figures on `2nd-generation/{illumina,aviti}/sequencer.html`; no file or branch has that name.

## Acceptance criteria

- Every applied change traces to a Codex or scout finding that the orchestrator confirmed at an exact line, and factual changes cite a source (manufacturer document or paper).
- Findings not applied are listed with the reason.
- Sources edited in `src/` only; `python3 tools/build.py` run; `python3 tools/build.py --check` prints `all pages up to date`.
- Each of the 6 built pages loads in headless Chrome with no console error, and stepping through every step throws none.
- Reading list in `tasks/reading-list.md`: per entry authors, year, title, journal or publisher, DOI or URL, one line on which page it supports. No entry that was not opened.

## Constraints

- Numbers and claims on the pages must come from a named source; where a figure is a schematic, the page says so.
- No push. Local commits only, diff shown to Zi.

## Out of scope

PacBio, Sanger, library prep pages; the cover page; redesign of the page shell.

## Plan

One writer (the orchestrator), sources in order: `core.js`, the two sequencer pages, the four flow cell pages; then build and the headless Chrome run.

Inputs: Codex review of the sequencer pages (10 findings), Codex review of the flow cell pages (15 findings), two fact-check scouts (Illumina/AVITI, Nanopore), a runtime scout. Tools: Codex CLI 0.178.0 (gpt-6.3-astra, read-only), Google Chrome headless driven over the DevTools protocol from node.

### Applied

| Source | Page | Change |
|---|---|---|
| Codex S1 | AVITI sequencer | Screen dots showed the base of the previous cycle during imaging; now the cycle being imaged |
| Codex S2 | both sequencers | Spots on the physical flow cell are coloured only while dye is on them (Illumina: incorporation to cleavage; AVITI: bind and image) |
| Codex S3 | AVITI sequencer | Step and unblock are separate phases fed from the cartridge; only the wash comes from the bottle |
| Codex S4 | Illumina sequencer | Cleavage mix is delivered from the cartridge, then a buffer wash; captions "CLEAVE DYE + BLOCK", "WASH" |
| Codex S5 | both sequencers | Each screen dot carries its base letter (colour is no longer the only cue) |
| Codex S6, scout | AVITI sequencer | Output comment tied to kit and instrument (Cloudbreak page; AVITI24 spec sheet LT-00035 Rev G) |
| Codex S7 | Illumina sequencer | "FOUR-CHANNEL EXAMPLE / COLOURS ARE SCHEMATIC" on the fascia; source comment names the two- and one-channel instruments |
| Codex S9 | AVITI sequencer | "CAMERA MOVING" and unlit optics until the shared camera is over the side |
| Codex S10 | `core.js` | The pending animation frame is cancelled when the fallback timer fires |
| scout | Illumina sequencer | Flow cell drawn with one lane, as its comment says (MiSeq style); was eight |
| screenshots | both sequencers | Screen text kept inside the screen; AVITI status light and read line no longer under the dots or behind the doors |
| Codex F1 | wash | "Library left" marked schematic and ends at "traces may remain", not 0 % |
| Codex F2 | wash | "Or: load a new library" refused while busy and once the flow cell is stored |
| Codex F3, scout | Nanopore flow cell | Warranty note: check before the first run, 2-8 °C, inside the warranty period, two business days; Flongle 50 and PromethION 5000 added (ONT flow cell check and warranty pages) |
| Codex F4, scout | wash | A check after a wash is not a warranty check; a wash does not repair pores |
| Codex F5 | Illumina flow cell | Label "8 LANES (HISEQ 2500 HIGH OUTPUT)" |
| Codex F6, F7 | Illumina flow cell | Comments match the drawing (32 beads; both strands seed); copies-per-cluster counts a round when it is finished |
| Codex F8 | Illumina flow cell | Index read messages say 6 bases, 2 drawn |
| Codex F9 | Illumina flow cell | Camera image appears at imaging, base call and FASTQ base after it; BCL quality Q37 = the F in the FASTQ cards |
| Codex F10, scout | AVITI flow cell | Q30/Q40 line tied to one 2 x 150 human run of the paper |
| Codex F11 | AVITI flow cell | "phi29 type" removed (the paper does not name the enzyme); base call message marked simplified; end-of-RCA message no longer claims where the circle stays |
| Codex F12 | Nanopore flow cell | "One well, a few nanometres across" corrected to a nanometre-wide pore in one of 2048 wells |
| Codex F14 | Nanopore flow cell | Sequencing loop stops at once on Reset |

### Not applied

| Source | Finding | Reason |
|---|---|---|
| Codex S8 | Reads are not derived from one insert, so read 2 is not shown as the other end | Only cycles 1-3 and 150 of each read are shown; nothing on screen contradicts it. A real insert model is a redesign |
| Codex F9 (part) | FASTQ headers show both indexes before the index reads | The cards show the files the run leaves behind |
| Codex F12 (part), scout | Pore scan every 1.5 h, 400 bases a second, 5 kHz, "do not press Stop" | Not found in the ONT documents opened; left as they are and listed as unverified |
| Codex F13 | Dated protocol revisions beside each recipe | Kits are named (SQK-LSK114, EXP-WSH004); revisions are in `tasks/reading-list.md` |
| Codex F15 | Patterns as well as colour on the channel grids | Legends with numbers exist; left for a design pass |
| scout | AVITI comments: 4-arm PEG, archaeal polymerase, 5 min 50 °C, TruSeq/Nextera, 2 lanes, 1 x 300 | Source comments or reference card; the scout could not confirm them and did not read the whole paper. Unverified, not changed |
| scout | "about 35 rounds, about 1000 copies" | No source opened; check against Bentley 2008 |

### Checks

- `python3 tools/build.py`, then `python3 tools/build.py --check`
- `node drive.mjs` (scratchpad): every action button on the six built pages clicked in order, Reset, clicked again, 390 px viewport; exceptions and console errors collected
- `node states.mjs` (scratchpad): screenshots of the sequencer screens in chosen phases through URL parameters
