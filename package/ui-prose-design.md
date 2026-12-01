# Yu Gothic UI Prose design notes

All Prose variants use Yu Gothic UI for Western scripts and symbols before the CJK blocks.

## Symbol assignments

### Yu Gothic

- U+2020–U+2021 daggers keep the generous spacing common in Japanese
  fonts such as Meiryo.
- U+2026 horizontal ellipsis stays centered vertically in Japanese text.
- U+2116 numero sign uses the "No." form.
- U+2329–U+232A angle brackets use the full-width forms. U+3008–U+3009
  are alternatives.

### Yu Gothic UI

- U+2013 en dash is uncommon in Japanese, where ～ (U+301C/FF5E) is the usual range mark.
- U+2014 em dash uses the Western form by default. Enable fwid for the
  Japanese form, which matches U+2015. Both faces share the U+2015 glyph shape.
- U+2018–U+201F quotation marks use Yu Gothic UI in all variants to match
  the Latin letters and digits. Yu Gothic Medium and Yu Gothic UI Regular
  produce the same glyphs with `fwid`. Yu Gothic Medium can also
  halve the outer spacing with `halt`, but the current `text-spacing-trim`
  behavior applies to brackets and Japanese punctuation and leaves these
  quotation marks untrimmed.
- U+2022 bullet is used as a list marker.
- U+2030 per mille sign and U+20AC euro sign match the faces used for
  the percent and yen signs, respectively.
- U+2039–U+203A single guillemets are unused in Japanese typography.
- U+2122 trademark sign matches the Latin letters and has no
  Japanese-specific form.

### Segoe UI

- Yu Gothic UI renders U+005C backslash as a yen sign. The Yen variants
  keep this glyph at every weight. In the standard and Horizontal variants,
  Segoe UI supplies the backslash glyph for consistent display across
  operating systems.
- U+03A9 capital omega (Ω) uses Segoe UI Semibold for the bold face (600)
  because the Yu Gothic UI Bold glyph has the same outline as Cyrillic
  lowercase i (U+0438, и). Yu Gothic UI has the correct Ω glyph at
  weights 200, 300, and 400.

## Shared default glyphs

In U+2000–U+2E7F (Yu Gothic Medium and Yu Gothic UI Regular, YuGothM.ttc v1.95),
FontForge found 664 matching outlines after expanding composite glyphs,
including the blank glyphs for U+2002 and U+2003. Their advance widths
also match. Ranges are inclusive.

U+2002–U+2003, U+2010–U+2012, U+2015–U+2016, U+201B, U+201F, U+2025,
U+2032–U+2037, U+203B–U+203F, U+2042, U+2044, U+2047–U+2049, U+2051,
U+205A, U+205D, U+2070, U+2074–U+2079, U+207F–U+2089, U+20A0–U+20A4,
U+20A6–U+20AB, U+20AE–U+20B1, U+20B8–U+20BA, U+20DD–U+20DE, U+20E3, U+2100,
U+2103, U+2105, U+2109–U+210A, U+210F, U+2113, U+2121, U+2126–U+2127,
U+212B, U+212E, U+2135, U+213B, U+2150–U+215E, U+2160–U+216B,
U+2170–U+217B, U+217F, U+2189, U+2190–U+2194, U+2196–U+2199, U+21C4–U+21C6,
U+21CB–U+21CC, U+21D0, U+21D2, U+21D4, U+21E6–U+21E9, U+21F5, U+2200,
U+2202–U+2203, U+2205–U+220B, U+220F, U+2211–U+2213, U+2219–U+221A,
U+221D–U+2220, U+2225–U+222E, U+2234–U+2235, U+223C–U+223D, U+2243, U+2245,
U+2248, U+2252, U+2260–U+2262, U+2264–U+2267, U+226A–U+226B, U+2272–U+2273,
U+2276–U+2277, U+2282–U+2287, U+228A–U+228B, U+2295–U+2298, U+229E, U+22A0,
U+22A5, U+22BF, U+22C4, U+22DA–U+22DB, U+2305–U+2307, U+2312, U+2318,
U+239B–U+23AD, U+23B0–U+23B1, U+23BE–U+23CC, U+23CE, U+2423, U+2460–U+254B,
U+2550, U+255E, U+2561, U+256A, U+256D–U+2573, U+2581–U+258F,
U+2594–U+2595, U+25A0–U+25A2, U+25AA–U+25AB, U+25B1–U+25B3, U+25B6–U+25B7,
U+25BC–U+25BD, U+25C0–U+25C1, U+25C6–U+25C7, U+25C9–U+25CC, U+25CE–U+25D3,
U+25E2–U+25E6, U+25EF, U+25FB–U+25FC, U+2600–U+2603, U+2605–U+2606, U+260E,
U+2616–U+2617, U+261C–U+261F, U+2640, U+2642, U+2660–U+266F, U+2672–U+267D,
U+26A0, U+26AA–U+26AB, U+26BD–U+26BE, U+26CB, U+2702, U+2713, U+271A,
U+273F–U+2740, U+2756, U+2776–U+2793, U+27A1, U+2934–U+2935, U+29BF,
U+29FA–U+29FB, U+2B05–U+2B07, U+2B1A, U+2B25–U+2B26, U+2B29, U+2B60–U+2B65,
U+2B82–U+2B83, U+2B95, U+2E40.

## Code points missing from both faces

In the same U+2000–U+2E7F range, 3,028 code points have no glyph mapping in
either face. The two faces cover the same 684 code points in this range.
Ranges are inclusive.

U+2000–U+2001, U+2004–U+200F, U+2017, U+2023–U+2024, U+2027–U+202F, U+2031,
U+2038, U+2040–U+2041, U+2043, U+2045–U+2046, U+204A–U+2050, U+2052–U+2059,
U+205B–U+205C, U+205E–U+206F, U+2071–U+2073, U+207A–U+207E, U+208A–U+209F,
U+20A5, U+20AD, U+20B2–U+20B7, U+20BB–U+20DC, U+20DF–U+20E2, U+20E4–U+20FF,
U+2101–U+2102, U+2104, U+2106–U+2108, U+210B–U+210E, U+2110–U+2112,
U+2114–U+2115, U+2117–U+2120, U+2123–U+2125, U+2128–U+212A, U+212C–U+212D,
U+212F–U+2134, U+2136–U+213A, U+213C–U+214F, U+215F, U+216C–U+216F,
U+217C–U+217E, U+2180–U+2188, U+218A–U+218F, U+2195, U+219A–U+21C3,
U+21C7–U+21CA, U+21CD–U+21CF, U+21D1, U+21D3, U+21D5–U+21E5, U+21EA–U+21F4,
U+21F6–U+21FF, U+2201, U+2204, U+220C–U+220E, U+2210, U+2214–U+2218,
U+221B–U+221C, U+2221–U+2224, U+222F–U+2233, U+2236–U+223B, U+223E–U+2242,
U+2244, U+2246–U+2247, U+2249–U+2251, U+2253–U+225F, U+2263, U+2268–U+2269,
U+226C–U+2271, U+2274–U+2275, U+2278–U+2281, U+2288–U+2289, U+228C–U+2294,
U+2299–U+229D, U+229F, U+22A1–U+22A4, U+22A6–U+22BE, U+22C0–U+22C3,
U+22C5–U+22D9, U+22DC–U+2304, U+2308–U+2311, U+2313–U+2317, U+2319–U+2328,
U+232B–U+239A, U+23AE–U+23AF, U+23B2–U+23BD, U+23CD, U+23CF–U+2422,
U+2424–U+245F, U+254C–U+254F, U+2551–U+255D, U+255F–U+2560, U+2562–U+2569,
U+256B–U+256C, U+2574–U+2580, U+2590–U+2593, U+2596–U+259F, U+25A3–U+25A9,
U+25AC–U+25B0, U+25B4–U+25B5, U+25B8–U+25BB, U+25BE–U+25BF, U+25C2–U+25C5,
U+25C8, U+25CD, U+25D4–U+25E1, U+25E7–U+25EE, U+25F0–U+25FA, U+25FD–U+25FF,
U+2604, U+2607–U+260D, U+260F–U+2615, U+2618–U+261B, U+2620–U+263F, U+2641,
U+2643–U+265F, U+2670–U+2671, U+267E–U+269F, U+26A1–U+26A9, U+26AC–U+26BC,
U+26BF–U+26CA, U+26CC–U+2701, U+2703–U+2712, U+2714–U+2719, U+271B–U+273E,
U+2741–U+2755, U+2757–U+2775, U+2794–U+27A0, U+27A2–U+2933, U+2936–U+29BE,
U+29C0–U+29F9, U+29FC–U+2B04, U+2B08–U+2B19, U+2B1B–U+2B24, U+2B27–U+2B28,
U+2B2A–U+2B5F, U+2B66–U+2B81, U+2B84–U+2B94, U+2B96–U+2E3F, U+2E41–U+2E7F.
