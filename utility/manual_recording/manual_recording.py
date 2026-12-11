"""Wait for MarkBench to stop a manual recording."""

import sys
import time
from pathlib import Path

PARENT_DIRECTORY = str(Path(__file__).resolve().parent.parent.parent)
sys.path.insert(1, PARENT_DIRECTORY)

from harness_utils.platform import is_linux
from harness_utils.report import seconds_to_milliseconds, write_report_json

HARNESS_DIR = Path(__file__).resolve().parent
RUN_DIR = HARNESS_DIR / "run"
STOP_FILE = RUN_DIR / "stop"


def claim_stop_file() -> None:
    while True:
        try:
            STOP_FILE.unlink()
            return
        except FileNotFoundError:
            time.sleep(0.2)


def main() -> None:
    linux = is_linux()
    if linux:
        from harness_utils.input import mangohud_log_toggle

        mangohud_log_toggle()

    try:
        start_time = seconds_to_milliseconds(time.time())
        claim_stop_file()
        end_time = seconds_to_milliseconds(time.time())
    finally:
        if linux:
            mangohud_log_toggle()

    write_report_json(
        RUN_DIR, "report.json", {"start_time": start_time, "end_time": end_time}
    )


if __name__ == "__main__":
    main()
