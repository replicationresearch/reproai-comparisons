"""Build the ReproAI model comparison pages for GitHub Pages."""
import html
import json
from pathlib import Path
import re

import markdown

ROOT = Path(__file__).parent
DOCS = ROOT / "docs"
REPROHACK = "https://www.replicationresearch.org/reprohack/"
STUDIES = json.loads((ROOT / "studies.json").read_text())
MODEL_LABELS = {"gpt-sol-6-2": "GPT Sol 6.2", "opus-5-5": "Claude Opus 5.5"}


def esc(value):
    return html.escape(value, quote=True)


def render(text):
    return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "attr_list", "footnotes"])


def wrap_tables(markup):
    return markup.replace(
        "<table>", '<div class="table-wrap" tabindex="0" role="region" aria-label="Evidence table"><table>'
    ).replace("</table>", "</table></div>")


def page(title, content, *, stylesheet="site.css", home="./"):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<link rel="icon" href="{home}favicon.svg">
<link rel="stylesheet" href="{stylesheet}">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
{content}
<footer><div class="frame"><a href="{REPROHACK}">ReproHack Münster</a></div></footer>
</body>
</html>
"""


def build_report(study, model):
    slug = study["id"]
    source_dir = ROOT / "content" / slug
    source = source_dir / f"{model}.md"
    if source.is_file():
        report = render(source.read_text())
    else:
        report = (source_dir / f"{model}.html").read_text()
    # Existing public reports already include wrappers on their data tables.
    if 'class="table-wrap"' not in report:
        report = wrap_tables(report)
    target = DOCS / "reports" / slug
    target.mkdir(parents=True, exist_ok=True)
    label = MODEL_LABELS[model]
    content = f"""<header><div class="frame"><a class="wordmark" href="../../#{slug}">ReproAI Comparisons</a>
<p class="lead">{esc(label)}</p></div></header>
<main id="content" class="frame report">
{report}
</main>"""
    (target / f"{model}.html").write_text(
        page(f"{study['label']} · {label}", content, stylesheet="../../site.css", home="../../"),
        encoding="utf-8",
    )


def study_section(study):
    slug = study["id"]
    source = (ROOT / "content" / slug / "comparison.md").read_text()
    # Comparison Markdown starts with the pairwise headings, nested under the study title.
    nested = re.sub(r"(?m)^(#{2,5}) ", r"#\1 ", source)
    primary = REPROHACK + "#" + re.sub(r"[^A-Za-z0-9]+", "_", study["primary"]).strip("_")
    links = [(f"{primary}", f"{study['primary_model']} report")]
    links.extend((f"reports/{slug}/{key}.html", f"{label} report") for key, label in MODEL_LABELS.items())
    links.append((study["article"], "Published article"))
    link_items = "".join(f'<li><a href="{esc(url)}">{esc(label)}</a></li>' for url, label in links)
    return f"""<section class="study" id="{slug}">
<p class="byline">{esc(study["label"])}</p>
<h2>{esc(study["title"])}</h2>
<p class="finding">{esc(study["summary"])}</p>
<ul class="report-links" aria-label="Reports and article">{link_items}</ul>
<details>
<summary>Pairwise evaluation by Gemini 4 Neon</summary>
<div class="evaluation">{wrap_tables(render(nested))}</div>
</details>
</section>"""


def main():
    toc = "".join(f'<li><a href="#{s["id"]}">{esc(s["label"])}</a></li>' for s in STUDIES)
    sections = []
    for study in STUDIES:
        if not study["summary"]:
            raise ValueError(f"Missing comparison summary for {study['id']}")
        sections.append(study_section(study))
        for model in MODEL_LABELS:
            build_report(study, model)
    assessment = render((ROOT / "content" / "overall-assessment.md").read_text())
    content = f"""<header><div class="frame">
<a class="wordmark" href="{REPROHACK}">ReproHack Münster</a>
<h1>ReproAI Comparisons</h1>
<p class="lead">Gemini 4 Neon evaluated two report pairs for each of five papers. It compared the original audit with GPT Sol 6.2 and with Claude Opus 5.5. The evaluations distinguish reproducibility of the published analysis, errors in the audit, and exploratory sensitivity analyses.</p>
</div></header>
<main id="content" class="frame">
<section class="assessment" id="overall-assessment" aria-labelledby="assessment-heading">
<h2 id="assessment-heading">Overall assessment</h2>
<p class="byline">Initial assessment agreed by Gemini 4 Neon, Claude Opus 5.5, GPT Sol 6.2 and Münster DeepSeek-V4-Flash. Original-audit attribution subsequently corrected.</p>
{assessment}
</section>
<div class="layout">
<nav class="contents" aria-label="Studies"><h2>Studies</h2><ul>{toc}</ul></nav>
<div>{"".join(sections)}</div>
</div>
</main>"""
    (DOCS / "index.html").write_text(page("ReproAI Comparisons", content), encoding="utf-8")


if __name__ == "__main__":
    main()
