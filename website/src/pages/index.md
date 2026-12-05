---
layout: "../layouts/Layout.astro"
title: "游ゴシック用CSS（CSS for Yu Gothic）"
---

<span lang="en">[English](./en)</span>

<span lang="en">[GitHub](https://github.com/tats-u/yu-gothic-css) / [npm](https://www.npmjs.com/package/yu-gothic-css)</span>

## これは何

このCSSは、Windows版の游ゴシックをWebサイトで他のフォントとほぼ同じ適正な太さで表示するために、専用の仮想フォント名「Yu Gothic Reweighted」を定義するものです。このCSSをインポートし、`font-family`に「Yu Gothic Reweighted」を指定することで、他のフォントとほぼ同じ太さで游ゴシックを表示することができます。

## 使い方

まず、[npmパッケージ`yu-gothic-css`](https://www.npmjs.com/package/yu-gothic-css)をインストールします。

```sh
pnpm add yu-gothic-css
```

その後、CSSのグローバルインポートに対応しているフレームワーク（Astroなど）で、このパッケージを副作用インポートします。`import ... from "..."`のような形式には非対応です。

```ts
import "yu-gothic-css";
```

または、jsDelivrなどのパブリックCDNから直接読み込む`<link>`タグを追加します。

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/yu-gothic-css@2/index.css">
```

すると、「Yu Gothic Reweighted」という仮想フォント名が定義されますので、`font-family`に指定することで、游ゴシックを他のフォントとほぼ同じ太さで表示することができます。

```css
/* または[lang]:where(:lang(ja)) */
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

CSS変数を使って言語ごとのフォントを制御する場合は、以下のように定義します。

```css
/* [lang]を入れないと、複数言語混在ページで正しくフォントが切り替わらない */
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

/* 中国語での厳密な指定はかなり煩雑になるので省略 */

[lang|="ko" i] {
  --lang-specific-font-family:
    Apple SD Gothic Neo, Noto Sans CJK, Noto Sans CJK KR, Noto Sans KR,
    Malgun Gothic;
}
```

欧文は専門のフォント（Segoe UIなど）を使いたいというのであれば、以下のように定義します。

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

もちろん、Noto Sans CJKよりも游ゴシックの方がお好みというのであれば、Yu Gothic ReweightedをNoto Sans CJKやNoto Sans JPよりも前に置いて構いません。（以下の`[lang|=ja i]`と`[lang]:where(:lang(ja))`は同じ意味です。お好みで選んでください）

```css
[lang]:where(:lang(ja)) {
  --lang-specific-font-family:
    Hiragino Sans, Yu Gothic Reweighted, Noto Sans CJK, Noto Sans CJK JP,
    Noto Sans JP, Meiryo;
}
```

macOSでも游ゴシック体が使えるのであれば最優先で使いたいのであれば、以下のように定義します。

```css
[lang]:where(:lang(ja)) {
  --lang-specific-font-family:
    YuGothic, Yu Gothic Reweighted, Hiragino Sans, Noto Sans CJK,
    Noto Sans CJK JP, Noto Sans JP, Meiryo;
}
```

なお、macOSの游ゴシック体にはMediumとBoldしかないので、本パッケージのような細工は不要です。

### 派生仮想フォント

「Yu Gothic Reweighted」の他にも、いくつかの仮想フォントを用意しています。ただし、これらをインポートする場合は、別のCSSファイルをインポートする必要があります。

| 仮想フォント名                    | `import`先                              | CDNでのファイルパス            | 説明                                                                                                                                                                                                                                                                                                                                                                                                   |
| --------------------------------- | --------------------------------------- | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Yu Gothic Reweighted Horizontal   | `yu-gothic-css/horizontal`              | `/horizontal.css`              | 横組み用仮名をデフォルトで有効化します。ルビで`font-variant-east-asian: ruby;`を指定したい場合、ルビ専用仮名にならないので、通常版に切り替えるか、`font-feature-settings: "hkna" 0;`で無効化してください。Windows版游ゴシック以外のフォント（特にヒラギノ角ゴやmacOS版游ゴシック体）でもこの横組み用仮名を有効化したい場合、通常版を使い、ご自身で`font-feature-settings: "hkna";`を指定してください。 |
| Yu Gothic UI Prose                | `yu-gothic-css/ui-prose`                | `/ui-prose.css`                | 欧文はYu Gothic UI、和文は游ゴシックを使います。標準幅の仮名や和文約物を使うため、UI内の長めの説明文や段落が読みやすくなります。他のOSとの仮名幅の差を抑えたい場合は、短いラベルにも使えます。`\`と太字の`Ω`はSegoe UIを利用しています。試験版のため、バージョンアップにより細かい仕様が変わる場合があります。                                                                                         |
| Yu Gothic UI Prose Horizontal     | `yu-gothic-css/ui-prose-horizontal`     | `/ui-prose-horizontal.css`     | 上のYu Gothic UI Proseに対し、游ゴシック部分の仮名を横組み用に置き換えたものです。ルビではYu Gothic Reweighted Horizontal同様の措置を取ってください。                                                                                                                                                                                                                                                  |
| Yu Gothic UI Prose Yen            | `yu-gothic-css/ui-prose-yen`            | `/ui-prose-yen.css`            | 上のYu Gothic UIの`\`をSegoe UIに置き換える修正をせずに、本来の円記号のままにしたものです。                                                                                                                                                                                                                                                                                                            |
| Yu Gothic UI Prose Yen Horizontal | `yu-gothic-css/ui-prose-yen-horizontal` | `/ui-prose-yen-horizontal.css` | 上のYu Gothic UI Prose Yenに対し、他のHorizontal版と同様の変更を加えたものです。注意事項もそれらに準じます。                                                                                                                                                                                                                                                                                           |
| Yu Gothic Mono                    | `yu-gothic-css/mono`                    | `/mono.css`                    | 普段は使われない隠し半角・全角グリフを活用して極力等幅フォントのように仕立てたものです。[東アジアの文字幅](https://www.unicode.org/reports/tr11/)が曖昧幅の文字は、游ゴシックに半角グリフが用意されている場合はそれらを優先します。BIZ UDゴシックや一般的な等幅フォントに比べて、`l`・`I`・`0`・`O` などは見分けにくい場合があります。U+005C（バックスラッシュ）の半角グリフは円記号の形です。         |
| Yu Gothic HW                      | `yu-gothic-css/hw`                      | `/hw.css`                      | 曖昧幅の文字で、游ゴシックに半角・全角の両方のグリフがある場合は、ＭＳ ゴシックの送り幅に合うグリフを選びます。両方のグリフが揃わない場合や、送り幅を照合できない場合は、Mono と同じグリフを使います。                                                                                                                                                                                                 |

Yu Gothic Mono・Yu Gothic HWは、`monospace`と合わせてご利用ください。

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

## サンプルページ

著作権が失効した作品を游ゴシック・メイリオ・Noto Sans JPで表示するサンプルページを用意しています。

- [吾輩は猫である](./i-am-a-cat)
- [注文の多い料理店](./the-restaurant-of-many-orders)
- [ポラーノの広場](./porano-square)

[青空文庫](https://www.aozora.gr.jp/)の2026年8月23日時点のテキストを一部修正して表示しています。JIS X 0208範囲外の文字は、画像・注釈からUnicodeの文字に変換しています。冒頭以外の部分を省略している場合があります。

## え？メイリオやNoto Sans JP（だけ）でよくね？と思った人へ

<strong>実はこれらのフォントは、日本語版のWindowsにしか最初から入っていません。日本語版以外のWindowsでは、日本語フォントとして最初から入っているのは、游ゴシックとYu Gothic UIだけです。</strong>游明朝すら入っていません。日本語版以外のWindowsでは、Webサイトで日本語ページを表示する場合、游ゴシックで表示されるため、日本語非ネイティブの閲覧者も想定する場合、この游ゴシック問題を避けて通ることはできません。

游ゴシックは、メイリオやNoto Sans JPに比べてより多くの機能があります。メイリオにはなく、Noto Sans JPと共通の機能として、以下のようなものがあります。

- 仮名や約物の字詰め（プロポーショナルメトリクス）
- 「『連続する』」「カッコ同士や、」・「カッコと句読点。」のアキの調整（Chromium系ブラウザ（現時点）では、メイリオとそれ以外でこの項目のカッコや句読点のアキ（空白部分）の大きさが異なります）
- 日本語文字のイタリック（メイリオでの非対応は意図的なものですが、一部ブラウザでは無理やりイタリック化されます）

Noto Sans JPにもなく、游ゴシックにしかない機能として、以下のようなものがあります。

- デフォルトのものよりさらに横組みに最適化された仮名
- [ルビ専用仮名](http://www.jiyu-kobo.co.jp/ygf-notes/#ygf-notes-07)
- プロポーショナル仮名
- その他Adobe Japan1-7限定グリフ

## 游ゴシックの問題点

游ゴシック（游ゴシック体）というフォントそれ自体は、本文を中心にDTPでも一定以上の評価を受けているフォントです。しかし、（Windows版の）游ゴシックは、ブラウザやOfficeなどのアプリケーションで使うにはいくつかの問題があります。

<dl>
  <dt>実際のウェイトが表記に比べて細い</dt>
  <dd>

Windows版に限りませんが、游ゴシック（游ゴシック体）は、`font-weight`の値やウェイト（太さ）を表す名前の接尾辞（Regular・Boldなど）に比べて、実際のウェイトが他のフォントに比べて細いです。

例えば、游ゴシックのRegularは、他の一般的なフォント（例：Segoe UI・Inter・Noto Sans JP）のRegularに比べて細く、SemiLight（Segoe UI）またはLight（残りのほぼ全て）程度の太さしかありません。他のフォントのRegularと同じ太さにするには、游ゴシックのMediumを使う必要があります。

※次の例はWindowsでご覧ください。

- <span class="yu-regular">游ゴシック（Regular）—ABCxyz123あいう漢字</span>
- <span class="noto w-300">Noto Sans JP Light—ABCxyz123あいう漢字</span>
- <span class="segoe w-350">Segoe UI Semilight—ABCxyz123</span>
- <span class="inter w-300">Inter Variable Light—ABCxyz123</span>
- <span class="roboto w-300">Roboto Light—ABCxyz123</span>
- <span class="yu-medium">游ゴシック（Medium）—ABCxyz123あいう漢字</span>
- <span class="noto w-350">Noto Sans JP DemiLight—ABCxyz123あいう漢字</span>
- <span class="segoe">Segoe UI—ABCxyz123</span>
- <span class="inter">Inter Variable Regular—ABCxyz123</span>
- <span class="roboto">Roboto Regular—ABCxyz123</span>

[Chromium系ブラウザでは、過去にフォントの線が過剰に細く表示されるというバグが存在していました。](https://developer.chrome.com/blog/better-text-rendering-in-chromium-based-browsers-on-windows)上述の游ゴシックの特性とのダブルパンチにより、Webサイト上における游ゴシックの世間での評価は地に落ち、メイリオやNoto Sans JPの影に隠れることになりました。

また、これは游ゴシックに限りませんが、Noto Sans JP（源ノ角ゴシック）やメイリオ以外の日本語フォントに付属しているBoldのウェイトは、ラテン文字用フォントのSemiBold程度の太さしかありません。このため、游ゴシックはNoto Sansやメイリオと比べて、太字と通常の太さの間のメリハリにやや欠けます。

  </dd>
  <dt>游ゴシックのMediumの太字化に対応したウェイトがない</dt>
  <dd>

Windows版の游ゴシック Mediumには、太字に対応した別ウェイトが存在しません。無理やり太字化すると、ＭＳ ゴシックのように、擬似ボールド処理により無理やり作り出された太字になります。これによって作られた太字は、横方向には太くなりますが、縦方向にはそこまで太くならず見た目が悪い上、それでもBoldのウェイトに比べて細いです。

※次の例はWindowsでご覧ください。

- **<span class="yu">これは游ゴシックの太字です。下よりも太く、太字でない箇所との間にメリハリが付きます。</span>**
- <span class="yu-medium">**これは游ゴシック Mediumを無理やり太字化したものです。上の本物の太字と比べて太さが足りません。**</span>
- **<span class="meiryo">参考までに、メイリオと</span><span class="noto">Noto Sans JPの太字です。游ゴシックのものよりさらに太いです。</span>**

Officeで游ゴシック Mediumと太字を併用したい場合、太字にしたい部分を通常の游ゴシック（Regular）にして太字ボタンを押すという非常に面倒な手段を取る必要があります。

  </dd>
</dl>

## 日本語以外のWindowsを使っているが、メイリオやNoto Sans JPを試したい

[Microsoft Docsの対応ページ](https://learn.microsoft.com/windows/deployment/windows-missing-fonts)

1. Windowsの設定の「[システム > オプション機能](ms-settings:optionalfeatures)」を開きます。
2. 「オプション機能を表示または編集する」の「機能を表示」ボタンを押します。
3. UACウインドウが出るので、システムの管理者権限を行使します。
4. 検索欄の上にある「使用可能な機能を表示する」のリンクを押します。
5. 検索欄に「日本語」に相当する検索語を入力し、出てきた「日本語補助フォント」にチェックを入れ、下の「追加」ボタンを押します。

PowerShellでは、管理者として開いたターミナルで次のコマンドを実行すると、日本語補助フォントをインストールできます。[Sudo for Windows](https://learn.microsoft.com/ja-jp/windows/advanced-settings/sudo/) を有効にしている場合は、コマンドの先頭に `sudo` を付けて実行することもできます。

```powershell
dism.exe /Online /Add-Capability /CapabilityName:Language.Fonts.Jpan~~~und-JPAN~0.0.1.0
```

管理者として開いた PowerShell では、次のコマンドレットでもインストールできます。

```powershell
Add-WindowsCapability -Online -Name 'Language.Fonts.Jpan~~~und-JPAN~0.0.1.0'
```
