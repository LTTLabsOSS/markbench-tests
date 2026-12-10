import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import Mock, patch

HARNESS_DIR = Path(__file__).resolve().parents[1] / "utility/manual_recording"
sys.path.insert(0, str(HARNESS_DIR))


def check_recording(system, toggles):
    toggle = Mock()
    linux_input = SimpleNamespace(mangohud_log_toggle=toggle) if toggles else None
    with (
        TemporaryDirectory() as directory,
        patch("platform.system", return_value=system),
        patch.dict(sys.modules, {"harness_utils.input": linux_input}),
    ):
        import manual_recording as harness

        run_dir = Path(directory)
        stop = run_dir / "stop"
        now = Mock(return_value=1.25)

        def request_stop(_):
            assert toggle.call_count == toggles // 2
            stop.touch()
            now.return_value = 2.75

        clock = SimpleNamespace(time=now, sleep=request_stop)
        with patch.multiple(harness, RUN_DIR=run_dir, STOP_FILE=stop, time=clock):
            harness.main()

        assert toggle.call_count == toggles
        assert not stop.exists()
        report = json.loads((run_dir / "report.json").read_text(encoding="utf-8"))
        assert report == {"start_time": 1250, "end_time": 2750}


if __name__ == "__main__":
    check_recording("Windows", 0)
    check_recording("Linux", 2)
