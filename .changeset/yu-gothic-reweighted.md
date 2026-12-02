---
"yu-gothic-css": major
---

BREAKING: Rename the virtual font families `Yu Gothic Weight Fixed` and `Yu Gothic Weight Fixed Horizontal` to `Yu Gothic Reweighted` and `Yu Gothic Reweighted Horizontal`, respectively.

In your stylesheets, replace every occurrence of `Weight Fixed` immediately following `Yu Gothic ` with `Reweighted`. Use a case-sensitive, literal Replace All from `Yu Gothic Weight Fixed` to `Yu Gothic Reweighted`. This also updates the `Horizontal` variant. The CSS import paths stay the same.
