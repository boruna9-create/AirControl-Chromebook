#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys
from pathlib import Path

from aircontrol.iphone import IPhone
from aircontrol.wda import WDAClient, WDAError
from aircontrol.refresh import RefreshManager


def main():
    p = argparse.ArgumentParser(prog="aircontrol")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    sub.add_parser("mount")
    sub.add_parser("wda-status")
    sub.add_parser("wda-launch")
    sub.add_parser("refresh-status")
    tap = sub.add_parser("tap"); tap.add_argument("x", type=float); tap.add_argument("y", type=float)
    swipe = sub.add_parser("swipe")
    for n in ("x1","y1","x2","y2"): swipe.add_argument(n, type=float)
    swipe.add_argument("duration", type=float, nargs="?", default=0.5)
    text = sub.add_parser("text"); text.add_argument("value")

    a = p.parse_args()
    phone = IPhone()
    wda = WDAClient()

    if a.cmd == "status":
        print(json.dumps(phone.info(), indent=2)); return
    if a.cmd == "mount":
        phone.mount_ddi(); return
    if a.cmd == "refresh-status":
        print(json.dumps(RefreshManager().status(), indent=2)); return
    if a.cmd == "wda-status":
        print(json.dumps(wda.status(), indent=2)); return
    if a.cmd == "wda-launch":
        phone.launch_wda(); return
    if a.cmd == "tap": wda.tap(a.x, a.y); return
    if a.cmd == "swipe": wda.swipe(a.x1,a.y1,a.x2,a.y2,a.duration); return
    if a.cmd == "text": wda.text(a.value); return


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, WDAError, subprocess.CalledProcessError) as e:
        print(f"AirControl error: {e}", file=sys.stderr)
        sys.exit(1)
