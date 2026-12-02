---
"yu-gothic-css": major
---

BREAKING: Rename the virtual font families `Yu Gothic Weight Fixed` and `Yu Gothic Weight Fixed Horizontal` to `Yu Gothic Reweighted` and `Yu Gothic Reweighted Horizontal`, respectively.

In your stylesheets, replace every occurrence of `Weight Fixed` immediately following `Yu Gothic ` with `Reweighted`. This updates both the standard and `Horizontal` variants. The CSS import paths stay the same.

Turn on case-sensitive search, then use Replace All with any of these options.

- Plain text — Find `Yu Gothic Weight Fixed` and replace with `Yu Gothic Reweighted`.
- Regex with lookbehind — Find `(?<=Yu Gothic )Weight Fixed` and replace with `Reweighted`.
- Regex without lookbehind — Find `(Yu Gothic )Weight Fixed` and replace with `$1Reweighted` in editors that use `$1` for the first capture group.
