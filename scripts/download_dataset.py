#!/usr/bin/env python3
"""Download the official SEM-FASTGym dataset into the repository-local data/ folder.

The upstream downloader remains the source of truth. This wrapper invokes it from
the pinned upstream checkout or reports the exact command when that checkout is
not available.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


UPSTREAM_DOWNLOADER = (
    "https://raw.githubusercontent.com/zzy-kevin/SEM-FASTGym/"
    "95d5048c8623050ba747a8a16940952c23c87350/scripts/download_dataset.py"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--upstream-checkout",
        type=Path,
        help="Path to a checkout of zzy-kevin/SEM-FASTGym",
    )
    args = parser.parse_args()

    if args.upstream_checkout:
        script = args.upstream_checkout / "scripts" / "download_dataset.py"
        if not script.is_file():
            raise SystemExit(f"Upstream downloader not found: {script}")
        return subprocess.call([sys.executable, str(script)])

    print("No upstream checkout supplied.")
    print(f"Clone the pinned repository and rerun with --upstream-checkout, or run:")
    print(f"  python {UPSTREAM_DOWNLOADER}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
