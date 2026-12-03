# ReproAI Comparisons

Gemini 4 Neon evaluations of reproducibility report pairs for five studies from ReproHack Münster. The original audits are hosted on [ReproHack](https://www.replicationresearch.org/reprohack/).

The GitHub Pages source is `main`, folder `/docs`. Edit the evaluations and reports in `content/` and study summaries in `studies.json`. Build the static pages with Python and `Markdown==3.10.2`.

```sh
python3 -m pip install Markdown==3.10.2
python3 build.py
```
