from __future__ import annotations

import requests


class RouterClient:
    def __init__(
        self,
        host: str,
        timeout: int = 30,
        username: str | None = None,
        password: str | None = None,
    ) -> None:
        self.host = host
        self.timeout = timeout
        self.username = username
        self.password = password

    def fetch_status_html(self) -> str:
        response = requests.get(
            f"https://{self.host}/status.php",
            timeout=self.timeout,
            verify=False,
            auth=(self.username, self.password) if self.username and self.password else None,
        )
        response.raise_for_status()
        return response.text
