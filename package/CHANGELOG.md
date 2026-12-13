# yu-gothic-css

## 2.1.0

### Minor Changes

- [`68f9c06`](https://github.com/tats-u/yu-gothic-css/commit/68f9c068069bc266ba31c639ff8ebe6285f7de1a) Thanks [@tats-u](https://github.com/tats-u)! - Add new virtual fonts "Yu Gothic Mono" and "Yu Gothic HW".

## 2.0.0

### Major Changes

- [#6](https://github.com/tats-u/yu-gothic-css/pull/6) [`0100bfd`](https://github.com/tats-u/yu-gothic-css/commit/0100bfdd29289034c6f6ba5e4fa6a58e1f7afe11) Thanks [@tats-u](https://github.com/tats-u)! - BREAKING: Rename the virtual font families `Yu Gothic Weight Fixed` and `Yu Gothic Weight Fixed Horizontal` to `Yu Gothic Reweighted` and `Yu Gothic Reweighted Horizontal`, respectively.

  In your stylesheets, replace every occurrence of `Weight Fixed` immediately following `Yu Gothic ` with `Reweighted`. This updates both the standard and `Horizontal` variants. The CSS import paths stay the same.

  Turn on case-sensitive search, then use Replace All with any of these options.
  - Plain text — Find `Yu Gothic Weight Fixed` and replace with `Yu Gothic Reweighted`.
  - Regex with lookbehind — Find `(?<=Yu Gothic )Weight Fixed` and replace with `Reweighted`.
  - Regex without lookbehind — Find `(Yu Gothic )Weight Fixed` and replace with `$1Reweighted` in editors that use `$1` for the first capture group.

## 1.2.0

### Minor Changes

- [`4f80bb7`](https://github.com/tats-u/yu-gothic-css/commit/4f80bb72b265a401a3296da5abd7ac535bb80479) Thanks [@tats-u](https://github.com/tats-u)! - Add Yu Gothic UI Prose Yen and Yu Gothic UI Prose Yen Horizontal, which display U+005C (`\`) with the original Yu Gothic UI yen-sign glyph.

### Patch Changes

- [`56c5604`](https://github.com/tats-u/yu-gothic-css/commit/56c5604a49eb06f1229fe628d0ed2f122b422eb8) Thanks [@tats-u](https://github.com/tats-u)! - Use the Yu Gothic UI glyph for Ω at non-bold weights in Yu Gothic UI Prose and Yu Gothic UI Prose Horizontal.

## 1.1.0

### Minor Changes

- [`467e75d`](https://github.com/tats-u/yu-gothic-css/commit/467e75dca57bb9ffb4ae34db05840ae8ea859855) Thanks [@tats-u](https://github.com/tats-u)! - Adds three virtual fonts. To use one, import the corresponding CSS and specify the virtual font name in `font-family`.

  | Virtual font name                   | CSS import                          | Description                                                                              |
  | ----------------------------------- | ----------------------------------- | ---------------------------------------------------------------------------------------- |
  | `Yu Gothic Weight Fixed Horizontal` | `yu-gothic-css/horizontal`          | Enables Yu Gothic's kana glyphs for horizontal writing.                                  |
  | `Yu Gothic UI Prose`                | `yu-gothic-css/ui-prose`            | Uses Yu Gothic UI for Latin and other characters, and Yu Gothic for Japanese characters. |
  | `Yu Gothic UI Prose Horizontal`     | `yu-gothic-css/ui-prose-horizontal` | Uses the same font pairing and enables Yu Gothic's kana glyphs for horizontal writing.   |

  The horizontal variants do not use ruby-specific kana glyphs.

## 1.0.1

### Patch Changes

- [`69e760c`](https://github.com/tats-u/yu-gothic-css/commit/69e760cd8d41c6a3faf04a9ccfd91de948b56a7a) Thanks [@tats-u](https://github.com/tats-u)! - Fix the incorrect virtual font name in README and other docs

  <span lang="ja">READMEなどドキュメントの仮想フォント名が間違っていたのを修正</span>

- [`14e2145`](https://github.com/tats-u/yu-gothic-css/commit/14e2145d30c2b991e4485aa85927b07db92778c3) Thanks [@tats-u](https://github.com/tats-u)! - Fix misalignment in README files for both Japanese and English versions

  <span lang="ja">日英のREADMEファイルの不整合を修正</span>

- [`9fb9dde`](https://github.com/tats-u/yu-gothic-css/commit/9fb9dde58e89e91bb018a8c1f5b0941f4b906f07) Thanks [@tats-u](https://github.com/tats-u)! - Remove Node.js version badge from README

  <span lang="ja">READMEからNode.jsのバージョンバッジを削除</span>

- [`d322d1e`](https://github.com/tats-u/yu-gothic-css/commit/d322d1ef4e4ae012c925aa6cb5057e74f5fe7d67) Thanks [@tats-u](https://github.com/tats-u)! - Fix an incorrect README note about the support status of `text-spacing-trim`.

  <span lang="ja">READMEの`text-spacing-trim`の対応状況に対する誤りの修正</span>

  We incorrectly assumed WebKit supported it, but it is actually unsupported. The README wording was corrected accordingly. No CSS changes were made.

  <div lang="ja">

  WebKitでは対応済みと思い込んでいましたが、実際には未対応でした。READMEの対応箇所を修正しました。CSSの修正はありません。

  </div>

## 1.0.0

### Major Changes

- [`dbec0e0`](https://github.com/tats-u/yu-gothic-css/commit/dbec0e0a3a6051dd2c47cc0b5b5ce7580d697f98) Thanks [@tats-u](https://github.com/tats-u)! - First release
