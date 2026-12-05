# Yu Gothic Mono and HW design notes

Both variants use Windows Yu Gothic to approximate a grid with half-em
and one-em cells for Japanese code and preformatted text. Mono favors
Yu Gothic's half-width alternates. HW follows the reference font's
width for characters with ambiguous East Asian Width (EAW) where
Yu Gothic can supply either width.

## Font faces and width selection

- CSS weights `200`, `300`, `400`, and `600` map to Yu Gothic Light,
  Regular, Medium, and Bold, respectively. Each weight has a base
  `@font-face` and later rules with `unicode-range` for the chosen
  width features and U+0020 SPACE.
- Both variants disable `kern`, `liga`, `clig`, and `calt` on these
  faces to reduce contextual changes to spacing and glyph selection.
  The code examples use `text-autospace: no-autospace` and
  `text-spacing-trim: space-all` to keep CSS text spacing from changing
  the grid.
- **Mono** selects `hwid` when it gives exactly 0.5em. Among the
  remaining EAW=A characters, it selects `fwid` when that gives exactly
  1em. Other eligible characters use the default glyph.
- **HW** consults the references only for EAW=A characters with a
  0.5em `hwid` glyph and a 1em glyph, either the default or `fwid`.
  It reads the default advance from MS Gothic or, if the character is
  absent there, BIZ UDGothic. A reference advance of 0.5em or 1em
  selects the Yu Gothic glyph with that width, preferring the default
  when it already matches. HW otherwise follows Mono's selection.
- The width substitutions exclude EAW=W and F, Unicode general
  categories `C` and `M`, zero-advance glyphs, and space separators
  other than NBSP. SPACE has its own rule. Characters missing from
  Yu Gothic use the page's fallback stack.

## Font versions and metrics

Measurements used Windows Yu Gothic 1.95, MS Gothic 5.32, and
BIZ UDGothic 2.02. HW checks BIZ UDGothic Regular for weights 200–400
and Bold for weight 600. The two BIZ UDGothic faces had identical
coverage and advances in this version.

The measurements use glyph mappings from `cmap`, width substitutions
from `GSUB`, and horizontal advances from `hmtx` in em units.
**Default** means the original Yu Gothic glyph unless a reference
font is named. Ranges are inclusive. The EAW categories use Unicode
16.0.0. [Unicode Standard Annex #11](https://www.unicode.org/reports/tr11/)

## EAW=A (Ambiguous)

Each Yu Gothic weight maps 799 EAW=A code points. The counts below
exclude 39 combining marks and one format character, leaving 759
eligible code points per weight.

| Selection | 0.5em | 1em | Other advances |
| --------- | ----: | --: | -------------: |
| Mono      |   115 | 583 |             61 |
| HW        |    71 | 627 |             61 |

### Yu Gothic feature selections

- **Mono `hwid` (108)** — U+00A1, U+00A8, U+00B4, U+00B7, U+00BD, U+00BF, U+00DF–U+00E1, U+00E8–U+00EA, U+00ED, U+00F3, U+00F9–U+00FA, U+00FC, U+2010, U+2013–U+2015, U+2018–U+2019, U+201C–U+201D, U+2022, U+203E, U+2103, U+223C, U+2500–U+254B, U+25B2, U+2640, U+2642.
- **Mono `fwid` (15)** — U+00A4, U+00AE, U+00BC, U+00BE, U+20AC, U+2122, U+2126, U+2153–U+2154, U+215B–U+215E, U+2225, U+2248.
- **HW `hwid` (62)** — the Mono `hwid` set with the 44 full-width selections below and U+2013 `–` and U+203E `‾` removed. Those two use the default 0.5em glyphs in HW.
- **HW `fwid` (19)** — the Mono `fwid` set plus U+2018–U+2019 and U+201C–U+201D.

### HW selections by reference advance

MS Gothic covers all 95 ambiguous code points with both Yu Gothic
widths. The lists give the Yu Gothic glyph that HW selects at all
four weights.

#### MS Gothic and BIZ UDGothic agree (50)

- **0.5em, default glyph (2)** — U+2013, U+203E.
- **0.5em, `hwid` (4)** — U+00B7, U+00BD, U+2014, U+2022.
- **1em, default glyph (40)** — U+00A8, U+00B4, U+2010, U+2015, U+2103,
  U+2500–U+2503, U+250C, U+250F–U+2510, U+2513–U+2514, U+2517–U+2518,
  U+251B–U+251D, U+2520, U+2523–U+2525, U+2528, U+252B–U+252C,
  U+252F–U+2530, U+2533–U+2534, U+2537–U+2538, U+253B–U+253C, U+253F,
  U+2542, U+254B, U+25B2, U+2640, U+2642.
- **1em, `fwid` (4)** — U+2018–U+2019, U+201C–U+201D.

The 44 full-width selections account for every code point whose
advance changes from 0.5em in Mono to 1em in HW.

#### MS Gothic only (45)

BIZ UDGothic 2.02 has no Unicode glyph mapping for any of these
45 code points in either Regular or Bold.

- **0.5em, `hwid` (45)** — U+223C, U+2504–U+250B, U+250D–U+250E,
  U+2511–U+2512, U+2515–U+2516, U+2519–U+251A, U+251E–U+251F,
  U+2521–U+2522, U+2526–U+2527, U+2529–U+252A, U+252D–U+252E,
  U+2531–U+2532, U+2535–U+2536, U+2539–U+253A, U+253D–U+253E,
  U+2540–U+2541, U+2543–U+254A.

### Representative glyphs

| Code point             | Mono                 | HW                   | Reference widths and Yu Gothic coverage                                                                                                      |
| ---------------------- | -------------------- | -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| U+2013 `–`, U+203E `‾` | 0.5em `hwid`         | 0.5em default        | Each default glyph has a different glyph ID from its `hwid` alternate in Yu Gothic Medium. Both references use 0.5em.                        |
| U+2018 `‘`             | 0.5em `hwid`         | 1em `fwid`           | Both references use 1em. Yu Gothic Medium's default advance is 530/2048em.                                                                   |
| U+2014 `—`             | 0.5em `hwid`         | 0.5em `hwid`         | Both references use 0.5em. The Yu Gothic default is 1em.                                                                                     |
| U+2500 `─`             | 0.5em `hwid`         | 1em default          | Both references use 1em. Both Yu Gothic Medium outlines reach the edges of their respective cells.                                           |
| U+2504 `┄`             | 0.5em `hwid`         | 0.5em `hwid`         | MS Gothic uses 0.5em. BIZ UDGothic has no mapping.                                                                                           |
| U+20AC `€`             | 1em `fwid`           | 1em `fwid`           | Both references use 0.5em. Yu Gothic supplies a proportional default and a 1em alternate.                                                    |
| U+2194 `↔`             | 1em default          | 1em default          | Both references use 0.5em. Yu Gothic supplies a 1em default glyph.                                                                           |
| U+00C6 `Æ`             | Proportional default | Proportional default | Both references use 0.5em. Yu Gothic Medium has a 2073/2048em advance and no width alternates.                                               |
| U+2551 `║`             | Page fallback        | Page fallback        | MS Gothic has a 0.5em glyph. It is one of 53 non-mark, non-control ambiguous characters covered by the references and absent from Yu Gothic. |

## EAW=Na (Narrow)

Both variants use `hwid` at 0.5em for U+0021–U+007E, U+00A2–U+00A3, U+00A5–U+00A6, U+00AC, and U+00AF. Both references also give these 100 code points a 0.5em advance.

- U+005C backslash and U+00A5 yen sign select the same half-em
  yen-sign glyph in Yu Gothic Medium. U+FFE5 fullwidth yen sign keeps
  its 1em default even though it has the same `hwid` alternate.
- MS Gothic also covers U+2985–U+2986 at 0.5em. Both positions are
  absent from Yu Gothic and BIZ UDGothic.

## Spaces, tabs, and combining sequences

- U+0020 SPACE has a separate CSS face. Its `size-adjust` of
  175.3425% scales the default advance from 584/2048em to 0.5em in
  all four weights. The vertical metric overrides compensate for
  the scaling. This addresses Firefox skipping the `hwid`
  substitution for isolated spaces and tab stops using the space
  advance before substitution. Both reference fonts have a 0.5em
  default space.
- U+00A0 NO-BREAK SPACE also has a default advance of 584/2048em,
  and both variants select its 0.5em `hwid` glyph. U+2003 EM SPACE
  keeps its 1em default. MS Gothic also gives U+2003 a 1em advance,
  and BIZ UDGothic has no mapping.
- Counts above measure individual glyph advances. If shaping composes
  U+0065 U+0301 (`e` plus combining acute accent) into U+00E9 (`é`),
  the resulting glyph can use the same half-em alternate as
  precomposed `é`. Browser shaping and fallback determine the
  actual cluster advance.

## EAW=H (Halfwidth)

Both variants use the default Yu Gothic advance. This gives 0.5em for 70 code points, including halfwidth kana, punctuation, and U+FFE8–U+FFEE. U+20A9 `₩` keeps its proportional advance (1905/2048em in Medium). The `fwid` forms of halfwidth kana are available at 1em and the CSS leaves them inactive.

MS Gothic covers all 71 at 0.5em. BIZ UDGothic covers 63 at 0.5em and omits U+20A9 and U+FFE8–U+FFEE.

## EAW=N (Neutral)

Both variants use `hwid` at 0.5em for these 29 positions. U+00A0, U+00AB, U+00BB, U+00C4, U+00C7, U+00D1, U+00D6, U+00DC, U+00E2, U+00E4, U+00E7, U+00EB, U+00EE–U+00EF, U+00F1, U+00F4, U+00F6, U+00FB, U+02BB–U+02BC, U+02C6, U+02DC, U+2011–U+2012, U+201A, U+2039–U+203A, U+2212, U+2219.

Both references cover 19 of these at 0.5em. MS Gothic alone covers another eight at 0.5em. U+02BB–U+02BC occur only in Yu Gothic among the three fonts.

The remaining 552 covered neutral code points use the Yu Gothic
default. For example, U+00A9 `©` stays proportional. Yu Gothic has a
1em `fwid` alternate and both references give `©` a 0.5em advance.

## EAW=W and F (Wide and Fullwidth)

Both variants keep the default Yu Gothic advance, which is 1em throughout the covered W and F sets except for the zero-advance combining marks U+3099–U+309A. Both reference fonts use 1em for every W or F code point they cover in this measurement.
