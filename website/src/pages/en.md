---
layout: "../layouts/Layout.astro"
title: "CSS for Yu Gothic"
lang: en
---

<span lang="ja">[日本語](../)</span>

[GitHub](https://github.com/tats-u/yu-gothic-css) / [npm](https://www.npmjs.com/package/yu-gothic-css)

## What is this?

This CSS defines a dedicated virtual font name "Yu Gothic Reweighted" to display the Windows version of Yu Gothic on websites with almost the same appropriate weight as other fonts. By importing this CSS and specifying "Yu Gothic Reweighted" in `font-family`, you can display Yu Gothic with almost the same weight as other fonts.

## How to use

First, install the [npm package `yu-gothic-css`](https://www.npmjs.com/package/yu-gothic-css).

```sh
pnpm add yu-gothic-css
```

Then, in a framework that supports global CSS imports (such as Astro), import this package for its side effects. The form `import ... from "..."` is not supported.

```ts
import "yu-gothic-css";
```

Alternatively, you can directly load it from a public CDN such as jsDelivr by adding a `<link>` tag.

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/yu-gothic-css@2/index.css">
```

This defines the virtual font name "Yu Gothic Reweighted", so by specifying it in `font-family`, you can display Yu Gothic with almost the same weight as other fonts.

```css
/* Or [lang]:where(:lang(ja)) */
[lang|="ja" i] {
  font-family:
    Hiragino Sans,
    Noto Sans CJK,
    Noto Sans CJK JP,
    Noto Sans JP,
    Yu Gothic Reweighted,
    Meiryo,
    sans-serif;
}
```

To control fonts for each language using CSS variables, define them as follows.

```css
/* If you don't include [lang], the font won't switch correctly on pages with multiple languages */
:root,
[lang] {
  font-family:
    var(--lang-specific-font-family, ""), -apple-system, BlinkMacSystemFont,
    "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}

[lang|="ja" i] {
  --lang-specific-font-family:
    Hiragino Sans, Noto Sans CJK, Noto Sans CJK JP, Noto Sans JP,
    Yu Gothic Reweighted, Meiryo;
}

/* Detailed Chinese font stacks are omitted because they would be quite complex. */

[lang|="ko" i] {
  --lang-specific-font-family:
    Apple SD Gothic Neo, Noto Sans CJK, Noto Sans CJK KR, Noto Sans KR,
    Malgun Gothic;
}
```

If you prefer a dedicated Latin font such as Segoe UI for Western text, define the font stack as follows.

```css
:root,
[lang] {
  --latin-font-family: "Segoe UI", Roboto, "Helvetica Neue", Arial;
  font-family:
    var(--latin-font-family, ""), var(--lang-specific-font-family, ""),
    -apple-system, BlinkMacSystemFont, sans-serif;
}

[lang|="ja" i] {
  --lang-specific-font-family:
    Hiragino Sans, Noto Sans CJK, Noto Sans CJK JP, Noto Sans JP,
    Yu Gothic Reweighted, Meiryo;
}
```

Of course, you can place "Yu Gothic Reweighted" before Noto Sans CJK and Noto Sans JP if you prefer Yu Gothic to Noto Sans CJK. The selectors `[lang|=ja i]` and `[lang]:where(:lang(ja))` below match the same elements; choose whichever you prefer.

```css
[lang]:where(:lang(ja)) {
  --lang-specific-font-family:
    Hiragino Sans, Yu Gothic Reweighted, Noto Sans CJK, Noto Sans CJK JP,
    Noto Sans JP, Meiryo;
}
```

To also prioritize Yu Gothic on macOS whenever it is available, define the font stack as follows.

```css
[lang]:where(:lang(ja)) {
  --lang-specific-font-family:
    YuGothic, Yu Gothic Reweighted, Hiragino Sans, Noto Sans CJK,
    Noto Sans CJK JP, Noto Sans JP, Meiryo;
}
```

Yu Gothic on macOS only has Medium and Bold weights, so it does not need the adjustments provided by this package.

### Derived virtual fonts

In addition to "Yu Gothic Reweighted", several other virtual fonts are available. However, if you want to import them, you need to import a different CSS file.

| Virtual Font Name                 | `import` Destination                    | File Path on CDN               | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| --------------------------------- | --------------------------------------- | ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Yu Gothic Reweighted Horizontal   | `yu-gothic-css/horizontal`              | `/horizontal.css`              | Enables horizontal Kana by default. If you want to specify `font-variant-east-asian: ruby;` for ruby text, it will not use ruby-specific Kana. Therefore, please switch to the standard version or disable it with `font-feature-settings: "hkna" 0;`. If you want to enable this horizontal kana on fonts other than the Windows version of Yu Gothic (especially Hiragino Sans or the macOS version of Yu Gothic), please use the standard version and specify `font-feature-settings: "hkna";` yourself. |
| Yu Gothic UI Prose                | `yu-gothic-css/ui-prose`                | `/ui-prose.css`                | Uses Yu Gothic UI for Latin characters and Yu Gothic for Japanese characters. Yu Gothic's standard-width kana and Japanese punctuation make longer UI text easier to read. The variant can also reduce differences in kana widths across operating systems, including in short labels. `\` and bold `Ω` use Segoe UI. As this is an experimental version, minor specifications may change with version updates.                                                                                             |
| Yu Gothic UI Prose Horizontal     | `yu-gothic-css/ui-prose-horizontal`     | `/ui-prose-horizontal.css`     | Replaces the Kana glyphs in the Yu Gothic UI Prose variant with horizontal ones. For ruby text, please take similar measures as with Yu Gothic Reweighted Horizontal.                                                                                                                                                                                                                                                                                                                                       |
| Yu Gothic UI Prose Yen            | `yu-gothic-css/ui-prose-yen`            | `/ui-prose-yen.css`            | Keeps Yu Gothic UI's original yen-sign glyph for `\` (U+005C).                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Yu Gothic UI Prose Yen Horizontal | `yu-gothic-css/ui-prose-yen-horizontal` | `/ui-prose-yen-horizontal.css` | Applies the same horizontal kana changes to Yu Gothic UI Prose Yen as the other Horizontal variants. The same usage notes apply.                                                                                                                                                                                                                                                                                                                                                                            |

### Pseudo-monospace Yu Gothic

These variants use hidden half-width and full-width glyphs that are not normally used to make the font as close to monospace as possible.

| Virtual font name | Import path          | CDN file    | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ----------------- | -------------------- | ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Yu Gothic Mono    | `yu-gothic-css/mono` | `/mono.css` | Makes the font as close to monospace as possible by using hidden half-width and full-width glyphs that are not normally used. For [East Asian Width Ambiguous](https://www.unicode.org/reports/tr11/) characters, it prefers Yu Gothic's half-width glyphs when available. Some characters, such as `l`, `I`, `0`, and `O`, may be harder to distinguish than in BIZ UDGothic or common monospace fonts. The half-width glyph for U+005C (backslash) has the shape of a yen sign. |
| Yu Gothic HW      | `yu-gothic-css/hw`   | `/hw.css`   | For East Asian Width Ambiguous characters with both half-width and full-width forms in Yu Gothic, HW selects the form that matches the advance in MS Gothic when a match is available. Otherwise, it uses the same glyph as Mono.                                                                                                                                                                                                                                                 |

Use Yu Gothic Mono and Yu Gothic HW together with `monospace`.

```ts
import "yu-gothic-css/hw";
```

```css
:is(pre, code):lang(ja) {
  font-family: "Yu Gothic HW", monospace;
  text-autospace: no-autospace;
  text-spacing-trim: space-all;
}
```

For Mono, import `yu-gothic-css/mono` and use `"Yu Gothic Mono", monospace`.

## Sample pages

I have prepared sample pages that display Japanese novels whose copyright has expired using Yu Gothic, Meiryo, and Noto Sans JP.

- [<span lang="ja">吾輩は猫である</span> (I Am a Cat)](../i-am-a-cat)
- [<span lang="ja">注文の多い料理店</span> (The Restaurant of Many Orders)](../the-restaurant-of-many-orders)
- [<span lang="ja">ポラーノの広場</span> (Porano Square)](../porano-square)

The text is partially modified from [Aozora Bunko](https://www.aozora.gr.jp/) as of August 23, 2026. Characters outside the JIS X 0208 range are converted from images and annotations to Unicode. Parts other than the beginning may be omitted.

## Wait, isn't Meiryo or Noto Sans JP (alone) good enough?

**In fact, these fonts are only pre-installed on Japanese versions of Windows (as you might suspect). On non-Japanese versions of Windows, the only Japanese fonts that are pre-installed are Yu Gothic and Yu Gothic UI.** Even Yu Mincho (serif version of Yu Gothic) is not included. On non-Japanese versions of Windows, when displaying Japanese pages on websites, Yu Gothic will be used, so if you also consider non-native Japanese viewers, you cannot avoid this Yu Gothic issue.

[Chromium-based browsers have had a bug in the past where the lines of fonts were displayed excessively thin.](https://developer.chrome.com/blog/better-text-rendering-in-chromium-based-browsers-on-windows) Combined with the aforementioned characteristics of Yu Gothic, this has led to a poor reputation for Yu Gothic on websites, overshadowed by Meiryo and Noto Sans JP.

Yu Gothic has more features compared to Meiryo and Noto Sans JP. Features that are not available in Meiryo but are common with Noto Sans JP include the following:

- Proportional spacing for kana and punctuation marks
- Adjustment of spacing for consecutive quotes and brackets (In Chromium-based browsers (as of now), the spacing for brackets and punctuation marks differs between Meiryo and other fonts)
- Italic for Japanese characters (The lack of support in Meiryo is intentional, but some browsers forcibly italicize them)

Features that are not available in Noto Sans JP but are unique to Yu Gothic include the following:

- Kana glyphs further optimized for horizontal writing than the default
- [Ruby-specific kana glyphs](http://www.jiyu-kobo.co.jp/ygf-notes/#ygf-notes-07)
- Proportional kana glyphs
- Other Adobe Japan1-7 limited glyphs

## Issues with Yu Gothic

Yu Gothic itself is a font that has received a certain level of evaluation in DTP, mainly for body text. However, the Windows version of Yu Gothic has several issues when used in browsers, Office, and other applications.

<dl>
  <dt>Actual weight is thinner than indicated</dt>
  <dd>

Not limited to the Windows version, Yu Gothic is actually thinner compared to other fonts than the value of `font-weight` or the suffix indicating the weight (Regular, Bold, etc.) would suggest.

For example, Yu Gothic Regular is thinner than the Regular of other common fonts (e.g. Segoe UI, Inter, and Noto Sans JP) and is only about the thickness of SemiLight (Segoe UI) or Light (most of the rest). To match the thickness of Regular in other fonts, you need to use Yu Gothic Medium.

- <span class="yu-regular">Yu Gothic (<span lang="ja">游ゴシック</span>) Regular—ABCxyz123<span lang="ja">あいう漢字</span></span>
- <span class="noto w-300">Noto Sans JP Light—ABCxyz123<span lang="ja">あいう漢字</span></span>
- <span class="segoe w-350">Segoe UI Semilight—ABCxyz123</span>
- <span class="inter w-300">Inter Variable Light—ABCxyz123</span>
- <span class="roboto w-300">Roboto Light—ABCxyz123</span>
- <span class="yu-medium">Yu Gothic (<span lang="ja">游ゴシック</span>) Medium—ABCxyz123<span lang="ja">あいう漢字</span></span>
- <span class="noto w-350">Noto Sans JP DemiLight—ABCxyz123<span lang="ja">あいう漢字</span></span>
- <span class="segoe">Segoe UI—ABCxyz123</span>
- <span class="inter">Inter Variable Regular—ABCxyz123</span>
- <span class="roboto">Roboto Regular—ABCxyz123</span>

Also, this is not limited to Yu Gothic, but the Bold weight included in Japanese fonts other than Noto Sans JP (Source Han Sans) and Meiryo is only about the thickness of SemiBold for Latin fonts like Segoe UI and Inter. Therefore, Yu Gothic lacks a bit of contrast between bold and regular compared to Noto Sans and Meiryo.

  </dd>
  <dt>No weight corresponding to bold for Yu Gothic Medium</dt>
  <dd>

The Windows version of Yu Gothic Medium does not have a separate weight that corresponds to bold. If you force it to be bold, it creates a pseudo-bold effect, much like MS Gothic, artificially generating bold text. Bold text created this way becomes thicker horizontally, but it does not get as thick vertically, resulting in a poor appearance, and it is still thinner compared to the actual Bold weight.

\* Please view the following example on Windows:

- **<span class="yu" lang="ja">これは游ゴシックの太字です。下よりも太く、太字でない箇所との間にメリハリが付きます。（<span lang="en">This is Yu Gothic bold. It is bolder than the text below, creating a clear contrast with the non-bold parts.</span>）</span>**
- <span class="yu-medium" lang="ja">**これは游ゴシック Mediumを無理やり太字化したものです。上の本物の太字と比べて太さが足りません。（This is Yu Gothic Medium forcefully made bold. Compared to the real bold text above, it is not thick enough.）**</span>
- <span class="noto" lang="ja">**これはNoto Sans JPの太字です。游ゴシックの太字よりも太く、太字でない箇所との間にメリハリが付きます。（This is Noto Sans JP bold. It is bolder than Yu Gothic bold, creating a clear contrast with the non-bold parts.）**</span>
- **For your reference, this is bold in the default Latin font. It is even bolder than the Yu Gothic one and as bold as and is nearly the same as <span class="noto">Noto Sans JP</span> and <span class="meiryo">Meiryo</span>.**

If you want to use both Yu Gothic Medium and Bold together in Office, you need to take the very cumbersome step of changing the part you want to bold to regular Yu Gothic (Regular) and then pressing the bold button.

  </dd>
</dl>

## I am using a non-Japanese version of Windows but want to try Meiryo or Noto Sans JP

[Corresponding Microsoft Docs page](https://learn.microsoft.com/windows/deployment/windows-missing-fonts)

1. Open "[System > Optional features](ms-settings:optionalfeatures)" in Windows settings.
2. Press the "Show features" button under "Show or edit optional features".
3. A UAC window will appear, so exercise your system administrator privileges.
4. Press the "Show available features" link above the search box.
5. Enter a search term corresponding to "Japanese" in the search box, check the "Japanese Supplemental Fonts" that appears, and press the "Add" button below.

To install Japanese Supplemental Fonts from PowerShell, run the following command in a terminal opened as administrator. If you have enabled [Sudo for Windows](https://learn.microsoft.com/en-us/windows/advanced-settings/sudo/), you can also run the command by prefixing it with `sudo`.

```powershell
dism.exe /Online /Add-Capability /CapabilityName:Language.Fonts.Jpan~~~und-JPAN~0.0.1.0
```

In a PowerShell session opened as administrator, you can also install the fonts with this cmdlet.

```powershell
Add-WindowsCapability -Online -Name 'Language.Fonts.Jpan~~~und-JPAN~0.0.1.0'
```
