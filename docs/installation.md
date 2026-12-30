# Installation and runtime prerequisites

## Current offline pattern

The only runnable example normalizes a bundled synthetic theHarvester event using Python standard-library code. It does not require theHarvester, credentials, or network access.

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional passive theHarvester installation

The README identifies theHarvester 4.11.1 installed from the upstream source/tag, not the unrelated PyPI `0.0.1` stub. Use the official [theHarvester repository](https://github.com/laramies/theHarvester) and its release-specific installation instructions. Verify the checked-out tag and Python dependency set; do not install the similarly named PyPI stub.

Live collection is limited to passive public-source lookups and authorized scope. Use only domains you own or are authorized to research; follow provider terms, rate limits, and API-key requirements. Store API keys outside the repository and never run active or intrusive modules under this cookbook's passive-only scope.

**Status: offline fixture runnable; theHarvester 4.11.1 install and live passive-source results are not validated here.**
