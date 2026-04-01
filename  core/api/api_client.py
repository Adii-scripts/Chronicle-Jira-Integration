import requests
from requests.exceptions import HTTPError
from TIPCommon.base.interfaces import Apiable

TIMEOUT = 15  # seconds


class JiraApiClient(Apiable):
    """
    HTTP client for the Jira Cloud REST API v3.
    Handles session setup, authentication, and error parsing.
    """

    def __init__(self, api_root: str, username: str, api_token: str, verify_ssl: bool):
        self.api_root = api_root
        self._session = requests.Session()
        self._session.auth = (username, api_token)
        self._session.verify = verify_ssl
        self._session.headers.update({
            "Accept": "application/json",
            "Content-Type": "application/json",
        })

    def _handle_response(self, response: requests.Response) -> dict:
        """
        Raises a human-readable error if the response is not successful,
        parsing Jira's errorMessages and errors fields where available.
        """
        try:
            response.raise_for_status()
        except HTTPError:
            try:
                error_body = response.json()
                messages = error_body.get("errorMessages", [])
                field_errors = error_body.get("errors", {})

                parts = messages[:]
                for field, msg in field_errors.items():
                    parts.append(f"{field}: {msg}")

                detail = " | ".join(parts) if parts else response.text
            except Exception:
                detail = response.text

            raise Exception(
                f"Jira API error [{response.status_code}]: {detail}"
            )

        return response.json()

    def create_issue(self, payload: dict) -> dict:
        """
        POST /rest/api/3/issue
        Creates a new Jira issue with the given payload.
        Returns the parsed JSON response containing 'id', 'key', and 'self'.
        """
        url = f"{self.api_root}/rest/api/3/issue"
        response = self._session.post(url, json=payload, timeout=TIMEOUT)
        return self._handle_response(response)
