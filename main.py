"""Entry point for the AI permit automation project."""

from __future__ import annotations

import argparse
import json

from workflows.permit_pipeline import run_pipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="AI permit automation runner")
    parser.add_argument(
        "--ui",
        action="store_true",
        help="Launch the local test UI instead of running one workflow.",
    )
    args = parser.parse_args()

    if args.ui:
        from ui.app import app

        app.run(debug=False)
        return

    result = run_pipeline()
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
