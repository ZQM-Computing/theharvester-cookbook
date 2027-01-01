# theHarvester Cookbook — normalize passive public-source reconnaissance results

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

## Purpose and scope

A **theHarvester cookbook** for passive reconnaissance from public sources. Patterns are drawn from the ZQM fleet's theHarvester 4.11.1 installs (source clone and tag checkout, never the PyPI 0.0.1 stub) and its passive crt.sh demo against zqmlabs.com only. Passive sources only — nothing active, nothing intrusive. It is intended for OSINT practitioners who enumerate domains, emails, and hosts passively. Validate each pattern against your own data, software versions, and operating environment before adopting it.

## Status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** theHarvester patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository has no GitHub Actions workflow. The documented local standard-library tests cover the offline fixture transformation and JSON serialization only; they do not execute theHarvester, contact passive data sources, or validate live reconnaissance results.

## Who this is for

OSINT practitioners who enumerate domains, emails, and hosts passively.

## Installation

See [docs/installation.md](docs/installation.md) for software setup, platform prerequisites, and verification boundaries.

For the defensive operating pattern, see [Public-source exposure review with theHarvester](docs/public-source-exposure-review.md).

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- theHarvester 4.11.1
- Python 3.11+
- An in-scope domain you own or are authorized to research

## Quickstart

The only runnable pattern is an offline transformation of a bundled fixture. From the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

Expected result: a fixture theHarvester email/host hit is flattened into a normalized record and the output is JSON-serializable. No credentials, network calls, or theHarvester binary are required. This does not run a reconnaissance job or contact any passive data source. Live-tool patterns remain planned; do not treat the fixture output as a real finding.

## Examples / Patterns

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

## Validation

The repository has no GitHub Actions workflow. The documented local standard-library tests cover the offline fixture transformation and JSON serialization only. They do not install or execute theHarvester 4.11.1, contact crt.sh or other passive sources, validate live result completeness, or verify fleet deployment. The historical passive crt.sh demo against zqmlabs.com is a separate fleet observation and is not reproduced by this offline pattern.

## Coordinate reference systems and spatial semantics

The offline fixture normalizes email/host reconnaissance fields and does not contain spatial coordinates or perform geographic analysis. No CRS/SRID, coordinate order, or units apply. Do not infer physical location from IP/domain metadata without a separate, appropriately sourced and uncertainty-aware geolocation method.

## Data provenance and licensing

The bundled input is a synthetic offline fixture; it is not a live reconnaissance result. The existing scope is passive public-source collection only—nothing active or intrusive. For any authorized live collection, retain source/provider, retrieval timestamp, query scope, collection version, and source terms; distinguish observed records from inferred associations. Repository code and fixture are MIT-licensed; theHarvester and collected third-party data retain their own licenses and terms.

## Performance and operational limits

The offline transformation processes a fixture and establishes no source coverage, request throughput, rate limit, result completeness, or runtime performance. TheHarvester's live source behavior and fleet version compatibility remain unverified by this repository. Do not increase request volume or add active techniques under the scope of this cookbook.

## Security

Limit live research to domains and assets you own or are explicitly authorized to assess. Keep API keys out of source control, command history, and logs; use protected environment configuration or a secret manager. Treat returned emails, hostnames, and metadata as sensitive where appropriate, minimize retention, and avoid publishing personal information. This repository documents passive collection only and does not authorize active scanning or intrusive testing.

## Relationships

- **Related passive collection:** [Amass cookbook](https://github.com/ZQM-Computing/amass-cookbook) and [SpiderFoot cookbook](https://github.com/ZQM-Computing/spiderfoot-cookbook) document separate offline result-normalization fixtures; no runtime integration is established.
- **Web extraction:** [Scrapy cookbook](https://github.com/ZQM-Computing/scrapy-cookbook) covers permitted site scraping and structured exports; it is a distinct workflow.
- **Documentation relationship:** [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks) indexes the series.

### More from this series

- [amass-cookbook](https://github.com/ZQM-Computing/amass-cookbook) — Passive subdomain enumeration and graph output
- [spiderfoot-cookbook](https://github.com/ZQM-Computing/spiderfoot-cookbook) — Passive OSINT automation as a service
- [scrapy-cookbook](https://github.com/ZQM-Computing/scrapy-cookbook) — Polite web scraping spiders, pipelines, and exports

## Maintenance

Maintained independently by ZQM Computing. The documented fleet tool is theHarvester 4.11.1, installed from source/tag checkout rather than the unrelated PyPI 0.0.1 stub. The offline pattern uses Python's standard library and does not require the upstream tool. Revalidate the source tag and passive-source behavior before adding any live pattern.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## License

MIT — see [LICENSE](LICENSE). theHarvester and third-party source data retain their own terms.
