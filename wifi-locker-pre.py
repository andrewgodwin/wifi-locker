#!/usr/bin/env python3

import time
from pathlib import Path
import subprocess

STATE_FILE = Path("/tmp/wifi-locker.state")


def main() -> None:
    """
    Main entrypoint while system is running that stores network info
    """

    # Read wifi networks
    network: str = ""
    output = subprocess.check_output(
        ["nmcli", "-t", "-f", "active,ssid", "dev", "wifi"]
    ).decode("ascii")
    for line in output.splitlines():
        if not line.strip():
            continue
        if line.startswith("yes:"):
            network = line[4:]
            break
    print("Network:", repr(network))

    # If we have a network, write it and the current time to the state file
    if network:
        with open(STATE_FILE, "w") as fh:
            fh.write(f"{int(time.time())}:{network}")


if __name__ == "__main__":
    main()
