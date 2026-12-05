"""Generate Yu Gothic Mono and HW CSS from Windows' local fonts."""

import argparse
import os
import unicodedata
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from textwrap import wrap

from fontTools.ttLib import TTCollection


YU_FACES = (
    (200, "YuGothL.ttc", "YuGothic-Light"),
    (300, "YuGothR.ttc", "YuGothic-Regular"),
    (400, "YuGothM.ttc", "YuGothic-Medium"),
    (600, "YuGothB.ttc", "YuGothic-Bold"),
)
HALF_EM = Fraction(1, 2)
FEATURE_DEFAULTS = ('"kern" 0', '"liga" 0', '"clig" 0', '"calt" 0')
PACKAGE_DIR = Path(__file__).resolve().parents[1] / "package"


def read_face(fonts_dir, filename, postscript_name):
    collection = TTCollection(fonts_dir / filename, lazy=True)
    for font in collection.fonts:
        if font["name"].getDebugName(6) == postscript_name:
            return font
    raise ValueError(f"{filename} does not contain {postscript_name}")


def advances(font, feature=None):
    cmap = font.getBestCmap()
    if feature:
        gsub = font["GSUB"].table
        lookups = {
            index
            for record in gsub.FeatureList.FeatureRecord
            if record.FeatureTag == feature
            for index in record.Feature.LookupListIndex
        }
        if len(lookups) != 1:
            raise ValueError(f"Expected one lookup for {feature}")
        lookup = gsub.LookupList.Lookup[lookups.pop()]
        if lookup.LookupType != 1:
            raise ValueError(f"Expected one single-substitution lookup for {feature}")
        substitutions = {
            original: alternate
            for subtable in lookup.SubTable
            for original, alternate in subtable.mapping.items()
        }
        cmap = {cp: substitutions[glyph] for cp, glyph in cmap.items() if glyph in substitutions}

    metrics = font["hmtx"].metrics
    em = font["head"].unitsPerEm
    return {cp: Fraction(metrics[glyph][0], em) for cp, glyph in cmap.items()}


def width_groups(yu, references):
    default, half, full = yu
    groups = defaultdict(list)
    for cp in sorted(default):
        char = chr(cp)
        category = unicodedata.category(char)
        if category.startswith(("C", "M")) or default[cp] == 0:
            continue
        # U+0020 has a dedicated face. Only NBSP uses width substitutions here.
        if category == "Zs" and cp != 0xA0:
            continue
        east_asian_width = unicodedata.east_asian_width(char)
        if east_asian_width in ("F", "W"):
            continue

        has_half = half.get(cp) == HALF_EM
        has_full = full.get(cp) == 1
        if references and east_asian_width == "A" and has_half and (default[cp] == 1 or has_full):
            target = next((widths[cp] for widths in references if cp in widths), None)
            if target in (HALF_EM, 1):
                if default[cp] != target:
                    feature = "hwid" if target == HALF_EM else "fwid"
                    groups[feature].append(cp)
                continue

        if has_half:
            groups["hwid"].append(cp)
        elif east_asian_width == "A" and has_full:
            groups["fwid"].append(cp)
    return groups


def unicode_ranges(codepoints):
    first = last = codepoints[0]
    for cp in codepoints[1:]:
        if cp != last + 1:
            yield f"U+{first:04X}" if first == last else f"U+{first:04X}-{last:04X}"
            first = cp
        last = cp
    yield f"U+{first:04X}" if first == last else f"U+{first:04X}-{last:04X}"


def face_rule(family, weight, source, feature=None, codepoints=None, descriptors=()):
    features = (*FEATURE_DEFAULTS, f'"{feature}"') if feature else FEATURE_DEFAULTS
    feature_lines = ",\n".join(f"    {feature}" for feature in features)
    lines = [
        "@font-face {",
        f'  font-family: "{family}";',
        f"  font-weight: {weight};",
        f'  src: local("{source}");',
        f"  font-feature-settings:\n{feature_lines};",
        *descriptors,
    ]
    if codepoints:
        ranges = f"{', '.join(unicode_ranges(codepoints))};"
        if len(f"  unicode-range: {ranges}") <= 80:
            lines.append(f"  unicode-range: {ranges}")
        else:
            lines.append("  unicode-range:")
            lines.extend(
                wrap(ranges, width=80, initial_indent="    ",
                     subsequent_indent="    ", break_on_hyphens=False)
            )
    lines.append("}")
    return "\n".join(lines)


def space_descriptors(font, space_advance):
    scale = HALF_EM / space_advance
    hhea = font["hhea"]
    em = font["head"].unitsPerEm
    return (
        "  /* Yu Gothic's hwid maps U+0020 to a half-em glyph. Firefox can skip",
        "     that substitution for isolated spaces, and tab stops use the original",
        "     space advance. Scale U+0020 to half an em and compensate its vertical metrics. */",
        f"  size-adjust: {float(scale * 100):.4f}%;",
        f"  ascent-override: {float(hhea.ascent * 100 / (em * scale)):.6f}%;",
        f"  descent-override: {float(-hhea.descent * 100 / (em * scale)):.6f}%;",
        f"  line-gap-override: {float(hhea.lineGap * 100 / (em * scale)):.6f}%;",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    windows = os.environ.get("WINDIR")
    parser.add_argument("--fonts-dir", type=Path, default=Path(windows) / "Fonts" if windows else None)
    args = parser.parse_args()
    if args.fonts_dir is None:
        parser.error("--fonts-dir is required outside Windows")

    ms = advances(read_face(args.fonts_dir, "msgothic.ttc", "MS-Gothic"))
    biz = advances(read_face(args.fonts_dir, "BIZ-UDGothicR.ttc", "BIZ-UDGothic"))
    biz_bold = advances(read_face(args.fonts_dir, "BIZ-UDGothicB.ttc", "BIZ-UDGothic-Bold"))

    yu_faces = []
    for weight, filename, postscript_name in YU_FACES:
        face = read_face(args.fonts_dir, filename, postscript_name)
        metrics = (advances(face), advances(face, "hwid"), advances(face, "fwid"))
        space = space_descriptors(face, metrics[0][0x20])
        yu_faces.append((weight, face["name"].getDebugName(4), metrics, space))

    for filename, family, match_reference in (
        ("mono.css", "Yu Gothic Mono", False),
        ("hw.css", "Yu Gothic HW", True),
    ):
        rules = ["/* Generated by scripts/generate-hw-css.py. */"]
        for weight, source, yu, space in yu_faces:
            # Later rules take precedence for their unicode-range within this weight.
            rules.append(face_rule(family, weight, source))
            references = (ms, biz_bold if weight == 600 else biz) if match_reference else ()
            for feature, codepoints in width_groups(yu, references).items():
                rules.append(face_rule(family, weight, source, feature, codepoints))
            rules.append(face_rule(family, weight, source, codepoints=[0x20], descriptors=space))
        (PACKAGE_DIR / filename).write_text("\n\n".join(rules) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
