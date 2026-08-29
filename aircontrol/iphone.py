import json
import subprocess


class IPhone:
    def _run(self, *args, capture=True):
        return subprocess.run(args, check=True, text=True, capture_output=capture)

    def info(self):
        r = self._run("pymobiledevice3", "usbmux", "list")
        devices = json.loads(r.stdout)
        iphones = [d for d in devices if d.get("DeviceClass") == "iPhone"]
        if not iphones:
            raise RuntimeError("No iPhone detected. In ChromeOS Settings > Linux > Manage USB devices, enable the iPhone, unlock it, and Trust this computer.")
        return iphones[0]

    @property
    def udid(self):
        return self.info()["Identifier"]

    def mount_ddi(self):
        self._run("pymobiledevice3", "mounter", "auto-mount", capture=False)

    def launch_wda(self):
        # Uses the standard WDA bundle IDs. The runner must already be validly signed and installed.
        cmd = [
            "pymobiledevice3", "developer", "wda", "launch",
            "com.facebook.WebDriverAgentRunner.xctrunner",
            "--xctrunner", "com.facebook.WebDriverAgentRunner.xctrunner",
            "--userspace",
        ]
        self._run(*cmd, capture=False)
