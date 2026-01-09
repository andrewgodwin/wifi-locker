#!/usr/bin/env python3

import os
import time
from pathlib import Path
import subprocess

CONFIG_PATH = Path("/etc/wifi-locker.conf")
LOG_FILE = Path("/tmp/wifi-locker.log")
STATE_FILE = Path("/tmp/wifi-locker.state")


def log(message: str) -> None:
    """
    Simplistic log function
    """
    with open(LOG_FILE, "a") as f:
        f.write(f"{time.strftime("%a %b %d %H:%M:%S %Z %Y")}: {message}\n")


def lock_graphical_sessions() -> list[str]:
    """
    Finds all graphical loginctl sessions and locks them
    """
    result = subprocess.run(
        ["loginctl", "list-sessions", "--no-legend"],
        capture_output=True,
        text=True,
    )
    sessions = []
    for line in result.stdout.strip().split("\n"):
        # Grab session ID
        if not line.strip():
            continue
        session_id = line.split()[0]

        # Check if this is a graphical session
        type_result = subprocess.run(
            ["loginctl", "show-session", session_id, "--property=Type"],
            capture_output=True,
            text=True,
        )
        if (
            "wayland" in type_result.stdout.lower()
            or "x11" in type_result.stdout.lower()
        ):
            log(f"Locking session {session_id}")
            subprocess.run(["loginctl", "lock-session", session_id])
    return sessions


def main() -> None:
    """
    Main entrypoint post-resume
    """

    try:
        # Read state file
        if not STATE_FILE.exists():
            log("No state file found")
            lock_graphical_sessions()
            return
        suspend_time, network_name = [
            x.strip() for x in STATE_FILE.read_text().strip().split(":", 1)
        ]
        elapsed = int(time.time()) - int(suspend_time)
        log(f"Elapsed time: {elapsed} seconds")

        # If there's no network, bail now
        if not network_name:
            log("Was not on a WiFi network")
            lock_graphical_sessions()
            return

        # Load config file
        elapsed_limit = 0
        with open(CONFIG_PATH, "r") as fh:
            for line in fh:
                if not line.strip():
                    continue
                bits = line.rsplit(" ", 1)
                if bits[0].lower() == network_name.lower():
                    elapsed_limit = int(bits[1])
                    log(f"Network {network_name} has time limit {elapsed_limit}")
                    break
            else:
                log(f"Network {network_name} not known")

        # Lock or not!
        if elapsed > elapsed_limit:
            log("Locking")
            lock_graphical_sessions()
        else:
            log(f"Not locking (only {elapsed} seconds elapsed)")
    except:
        # On any exception, lock the screen for safety
        lock_graphical_sessions()
        raise


if __name__ == "__main__":
    main()
