# Changelog

All notable changes. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow
SemVer for `versionName`; `versionCode` is the git commit count (D-73). User-facing release notes for each
build are in `RELEASE_NOTES.md`.

## [Unreleased] - The final look of the canvas (not published)

### Changed
- The app follows the final design canvas: the "night and turquoise" palette, arch-shaped surfaces, Peyda for
  words, IBM Plex Sans Arabic for numbers and Noto Naskh Arabic for the advice of the day (D-UI3).
- Market is rebuilt from the boards: prices with their header, off state and consent sheet; the coin sheet with its
  chart, stats and alert rule; News with the next release, its countdown and two reminders, releases by day and the
  expired list; My coins; Alerts; and the full-screen price alarm (D-UI3, D-99).
- About and the licences screen credit the fonts of the final look.
- The welcome picture is new: the winged sun of ancient Persia over the columns of Persepolis, whose steps rise like
  the bars of a chart; the house is gone. The mark of Andarz stands in the middle of the sun (D-UI4).
- The eight-pointed star tiles on the advice card and the constitution card are replaced by a frieze of Persepolis
  rosettes and candlesticks and by a round emblem (rosette and radial chart) (D-UI4).

### Tests
- News logic (days, same-time slots, countdown, release figures), coin sheet logic, and the alarm's time left and
  figure runs (`:market`).

## [0.12.0] — Myket and Bazaar readiness (not published)

### Added
- Terms of use, privacy policy and risk warning in Persian and English (D-96). They are shown once before
  first use and need an explicit tick and tap to accept. They are always available from More, Settings and
  About, and are published at https://mobitsolidity.github.io/Andarz-apk/ (generated from the same text).
- `docs/release/IRAN_STORES.md`: the Myket and Bazaar steps, listing text, the permission note for reviewers,
  and the licence-question ticket.

### Changed
- Package name is now `ir.mobitmaster.andarz` (D-95). This is final; it cannot change after the first upload.
- About describes the app as made for any trader instead of one person's constitution (D-97).
- Today loads only open trades from the database, not the whole journal (D-98).
- Build: `resourceConfigurations` → `androidResources.localeFilters` (AGP 8.9). Toolchain: compile/target SDK
  36, AGP 8.9.1, Gradle 8.11.1 (owner's update, verified).

### Tests
- Legal content parity, hosts named, support address, hosted page in sync, nothing accepted by default,
  acceptance never exported (app); acceptance persistence (data); open-trade query on 2 000 rows with the
  index plan (data).

## [0.11.0] — English, hidden amounts, glossary (not published)

### Added
- Display language: Persian or English, in Settings → Appearance (D-90). English is left to right, with Latin
  digits and the Gregorian calendar by default; the constitution's live numbers follow.
- Eye button on Today and a Settings switch to hide equity and dollar P&L everywhere (D-91).
- Learn → Glossary: 165 trading and exchange terms in ten sections, searchable, in both languages (D-92).

### Fixed
- The calculator label in the bottom bar lost its last letter on narrow phones; labels now shrink to fit (D-93).
- Content keeps a readable column on tablets and in landscape (D-93).

### Tests
- English content parity (keys, placeholders, live clauses, no stray Persian).
- Glossary integrity.
- Language and amount-mask settings.
- Narrow-phone layouts in both directions.
- Worked examples of every formula (D-94).

## [0.10.0] — appearance v2 "Ledger" (not published)

### Changed — appearance v2 "Ledger" (D-UI2, UI only)
- New graphite / emerald / gold / coral palette for dark and light themes; contrast table recomputed.
- Every typography role uses Vazirmatn (several used the system font before); light display figures.
- Unified buttons, chips and screen headers; readable disabled buttons; check icon on selected chips.
- Today hero reworked (equity figure, coloured day P&L with arrow, week/drawdown split); More is a card list.
- No change to data, engine, database, backup format, navigation or behaviour.

### Changed — repository layout (D-89)
- **BREAKING (layout only):** the Gradle project moved from `ANDARZ/` to the repository root. Clone and run
  `./gradlew build` at the root. Code, database schema, backup format and build guards are unchanged.
- Documents sorted into `docs/{project,release,testing,audit,reference}` with an index (`docs/README.md`);
  prompts and briefs collected in `prompts/`.
- New `README.md` (English) and `README.fa.md` (Persian).

### Removed
- March's original sources (`Bazaaryar/`) and the CI workflow that rebuilt them; the one-time migration
  scripts and their raw output; duplicate files (root kickoff copy, `.docx` brief, golden-vector copy). The
  previous layout is kept at tag `pre-restructure`.

## [0.9.2] — audit release (not published)

### Fixed
- A failed action (invalid state rejected by the journal, full storage) no longer closes the app; a
  message appears at the bottom of the screen instead (A-01, D-82).
- An open trade with missing execution data (old backup, hand-edited import) is shown read-only instead of
  crashing the trade screen (A-02).
- Three icon buttons were smaller than 48 dp (My coins remove, News reminder and clock) (U-01, D-85).
- Seven tappable cards now announce themselves as buttons to TalkBack (U-02).

### Performance
- Clocks and the rules-session poll stop when the app is in the background (P-01, D-83).
- Wording, notification channels and the outgoing-file purge are prepared off the main thread at start
  (P-02, D-84).

### Tests
- `UiErrorsTest`, `TouchTargetSourceTest`, `ProcessDeathTest` (JVM) and `ColdStartE2ETest` (instrumented, run
  on a device).

### Docs
- `AUDIT.md` (findings register, health score, verdict), `TESTING.md`, `RELEASE.md`, `STORE_LISTING.md`,
  `ROADMAP.md`, `docs/audit/sbom.txt`; decisions D-82…D-88.

No breaking change: database schema (v2), backup format (`ANDZ` v1), routes and settings are unchanged.

## [0.9.1] — Android skills review

### Fixed
- Notification deep links accept only allow-listed routes (D-78).
- Edge-to-edge insets: content never under the status, navigation bar or keyboard (D-79).
- Fonts referenced through `R.font` so resource shrinking keeps them; R8 rules trimmed (D-80).
- Settings results as snackbar; ledger delete asks first; no truncated numbers at 200 % font (D-81).

## [0.9.0] — first feature-complete build

See `RELEASE_NOTES.md` § 0.9.0.
