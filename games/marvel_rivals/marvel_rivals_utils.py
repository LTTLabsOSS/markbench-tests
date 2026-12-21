"""Marvel Rivals test script utils"""

import logging
import os
import re
import shutil
import sys
from pathlib import Path

PARENT_DIRECTORY = str(Path(__file__).resolve().parent.parent.parent)
sys.path.insert(1, PARENT_DIRECTORY)
from harness_utils.paths import game_install_path

logger = logging.getLogger(__name__)

SCRIPT_DIRECTORY = Path(__file__).resolve().parent
STEAM_GAME_ID = 2767030
APPDATA = os.getenv("LOCALAPPDATA")
CONFIG_LOCATION = f"{APPDATA}\\Marvel\\Saved\\Config\\Windows"
CONFIG_FILENAME = "GameUserSettings.ini"


def read_resolution():
    """Gets resolution width and height values from local file"""
    height_pattern = re.compile(r"ResolutionSizeY=(\d+)")
    width_pattern = re.compile(r"ResolutionSizeX=(\d+)")
    cfg = f"{CONFIG_LOCATION}\\{CONFIG_FILENAME}"
    height = 0
    width = 0
    with open(cfg, encoding="utf-8") as file:
        lines = file.readlines()
        for line in lines:
            height_match = height_pattern.search(line)
            width_match = width_pattern.search(line)
            if height_match is not None:
                height = height_match.group(1)
            if width_match is not None:
                width = width_match.group(1)
    return (height, width)


def find_latest_benchmarkcsv():
    """find latest log from the benchmark"""
    appdata_path = os.getenv("LOCALAPPDATA")
    benchmarkcsv_dir = Path(appdata_path) / "Marvel" / "Saved" / "Benchmark"
    files = [
        os.path.join(benchmarkcsv_dir, file)
        for file in os.listdir(benchmarkcsv_dir)
        if os.path.isfile(os.path.join(benchmarkcsv_dir, file))
    ]
    latest_file = max(files, key=os.path.getmtime)
    return latest_file

def copy_skip() -> None:
    """Copies launcher skip file"""
    skip_file = "launch_record"
    src_path = SCRIPT_DIRECTORY / skip_file

    dest_path = game_install_path(STEAM_GAME_ID) / skip_file

    logger.info("Copying Marvel Rivals launcher skip: %s -> %s", src_path, dest_path)
    shutil.copy(src_path, dest_path)
