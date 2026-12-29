# theHarvester Cookbook

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A **theHarvester cookbook** for passive reconnaissance from public sources. Patterns are drawn from the ZQM fleet's theHarvester 4.11.1 installs (source clone and tag checkout, never the PyPI 0.0.1 stub) and its passive crt.sh demo against zqmlabs.com only. Passive sources only — nothing active, nothing intrusive. It is intended for OSINT practitioners who enumerate domains, emails, and hosts passively. Validate each pattern against your own data, software versions, and operating environment before adopting it.

## Repository role and status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** theHarvester patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository has no GitHub Actions workflow. The documented local standard-library tests cover the offline fixture transformation and JSON serialization only; they do not execute theHarvester, contact passive data sources, or validate live reconnaissance results.

## Who this is for

OSINT practitioners who enumerate domains, emails, and hosts passively.

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- theHarvester 4.11.1
- Python 3.11+
- An in-scope domain you own or are authorized to research

## Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Flatten a theHarvester email/host hit. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |

## Repository layout

```text
theharvester-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Verification

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## More from this series

- [amass-cookbook](https://github.com/ZQM-Computing/amass-cookbook) — Passive subdomain enumeration and graph output
- [spiderfoot-cookbook](https://github.com/ZQM-Computing/spiderfoot-cookbook) — Passive OSINT automation as a service
- [scrapy-cookbook](https://github.com/ZQM-Computing/scrapy-cookbook) — Polite web scraping spiders, pipelines, and exports
