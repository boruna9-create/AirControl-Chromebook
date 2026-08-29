import requests


class WDAError(RuntimeError):
    pass


class WDAClient:
    def __init__(self, base="http://127.0.0.1:8100", timeout=3):
        self.base = base.rstrip("/")
        self.timeout = timeout
        self.session_id = None

    def _get(self, path):
        try:
            r = requests.get(self.base + path, timeout=self.timeout)
            r.raise_for_status(); return r.json()
        except requests.RequestException as e:
            raise WDAError(f"Cannot reach WDA at {self.base}: {e}") from e

    def _post(self, path, payload):
        try:
            r = requests.post(self.base + path, json=payload, timeout=self.timeout)
            r.raise_for_status(); return r.json() if r.content else {}
        except requests.RequestException as e:
            raise WDAError(f"WDA request failed: {e}") from e

    def status(self):
        return self._get("/status")

    def _session(self):
        if self.session_id:
            return self.session_id
        data = self._post("/session", {"capabilities": {"alwaysMatch": {}}})
        sid = data.get("sessionId") or data.get("value", {}).get("sessionId")
        if not sid:
            raise WDAError(f"WDA did not return a session id: {data}")
        self.session_id = sid
        return sid

    def tap(self, x, y):
        sid = self._session()
        return self._post(f"/session/{sid}/wda/tap/0", {"x": x, "y": y})

    def swipe(self, x1, y1, x2, y2, duration=0.5):
        sid = self._session()
        return self._post(f"/session/{sid}/wda/dragfromtoforduration", {
            "fromX": x1, "fromY": y1, "toX": x2, "toY": y2, "duration": duration
        })

    def text(self, value):
        sid = self._session()
        return self._post(f"/session/{sid}/wda/keys", {"value": list(value)})
