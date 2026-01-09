# WiFi Locker

A small set of Python scripts and systemd services that selectively locks your machine depending on the WiFi network that it is on and how long has elapsed since it went to sleep.

For example, at home you may want your laptop to wake without being locked for 5 minutes after it went to sleep, but when you are out travelling you want it to be immediate.

## Installation

Run `make install` to place all the scripts into the right places. You will need a system that has Python 3 or higher installed (but no other dependencies).

Add a config file in `/etc/wifi-locker.conf` that lists the WiFi networks you want to stay unlocked on and the amount of time to do so, one per line:

```
MyNetwork1 300
MyNetwork2 450
```

If your desktop environment has screen locking set to lock on suspend, you will have to unset that; this script will do it separately.

The times are given in seconds, and there is up to a 20 second leeway shorter that they may trigger (so if you say 100 seconds, your machine may lock after only 81).

## How it works

One systemd service writes the current WiFi network name and time to a state file on a regular basis, and then when the system resumes, sees how long it's been since the file was last written and what the network was.
