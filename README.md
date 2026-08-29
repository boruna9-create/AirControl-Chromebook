# AirControl Chromebook

AirControl is an experimental Chromebook/Linux controller for a personally owned iPhone.

## Goal

- Detect a USB-connected iPhone from Crostini/Penguin
- Check Developer Disk Image / WDA state
- Start a preinstalled WebDriverAgent (WDA)
- Provide a local control API for tap, swipe, text, and Home actions
- Track the free provisioning expiry date and warn/refresh before expiration

## Important limitation

Apple's free Personal Team provisioning still expires. AirControl does **not** bypass Apple's signing rules; the refresher is designed to renew/reinstall legitimately provisioned WDA before expiry. Linux free-provisioning is handled through an external provisioning backend (for example a locally installed compatible AltServer-Linux/SideServer-style backend) rather than storing an Apple Account password in this repository.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python aircontrol.py status
```

Expected existing tools: `pymobiledevice3`, `resigner`, and Appium/XCUITest WDA files.

## Commands

```bash
python aircontrol.py status
python aircontrol.py mount
python aircontrol.py wda-status
python aircontrol.py wda-launch
python aircontrol.py tap 200 400
python aircontrol.py swipe 200 700 200 200 0.5
python aircontrol.py text "hello"
python aircontrol.py refresh-status
```

The first milestone is USB control. Wireless support will only be enabled after it is proven reliable on the target iOS version.
