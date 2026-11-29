#!/usr/bin/env python3
"""Flatten a theHarvester email/host hit.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"email":"person@example.test","host":"mail.example.test","type":"email"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"email": data.get("email", ""), "host": data.get("host", ""), "type": data.get("type", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
