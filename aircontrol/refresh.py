import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

STATE = Path.home() / ".aircontrol" / "provisioning.json"


class RefreshManager:
    """Tracks legitimate free provisioning and delegates renewal to a local backend.

    AirControl deliberately does not bypass Apple's signing checks. A compatible local
    provisioning backend can be configured with AIRCONTROL_REFRESH_COMMAND. The command
    is invoked by a future UI only after explicit setup; passwords are never stored here.
    """

    def status(self):
        result = {"configured": bool(os.getenv("AIRCONTROL_REFRESH_COMMAND")), "state_file": str(STATE)}
        if not STATE.exists():
            result.update({"provisioned": False, "message": "No provisioning state recorded yet."})
            return result
        data = json.loads(STATE.read_text())
        result.update(data)
        expiry = data.get("expires_at")
        if expiry:
            exp = datetime.fromisoformat(expiry.replace("Z", "+00:00"))
            result["seconds_remaining"] = int((exp - datetime.now(timezone.utc)).total_seconds())
            result["needs_refresh"] = result["seconds_remaining"] < 48 * 3600
        return result

    def refresh(self):
        command = os.getenv("AIRCONTROL_REFRESH_COMMAND")
        if not command:
            raise RuntimeError("No free-provisioning backend configured yet.")
        subprocess.run(command, shell=True, check=True)
