from .auth import SessionAuthenticationParameters
from .api.api_client import JiraApiClient


class JiraManager:
    """
    Business logic layer. Formats payloads and delegates HTTP calls
    to JiraApiClient.
    """

    def __init__(self, auth_params: SessionAuthenticationParameters):
        self._client = JiraApiClient(
            api_root=auth_params.api_root,
            username=auth_params.username,
            api_token=auth_params.api_token,
            verify_ssl=auth_params.verify_ssl,
        )

    @staticmethod
    def _parse_labels(labels_str: str) -> list[str]:
        """
        Converts a comma-separated label string into a clean list.
        Example: "security, soar, alert" -> ["security", "soar", "alert"]
        """
        if not labels_str or not labels_str.strip():
            return []
        return [label.strip() for label in labels_str.split(",") if label.strip()]

    @staticmethod
    def _build_adf_description(text: str) -> dict:
        """
        Wraps plain text in Atlassian Document Format (ADF) for the
        Jira v3 API description field.
        """
        return {
            "version": 1,
            "type": "doc",
            "content": [
                {
                    "type": "paragraph",
                    "content": [
                        {
                            "type": "text",
                            "text": text,
                        }
                    ],
                }
            ],
        }

    def create_issue(
        self,
        project_key: str,
        summary: str,
        description: str,
        issue_type: str,
        labels_str: str,
    ) -> dict:
        """
        Builds the Jira v3 issue payload and calls the API client.
        Returns the raw API response dict (contains 'key', 'id', 'self').
        """
        labels = self._parse_labels(labels_str)

        payload = {
            "fields": {
                "project": {
                    "key": project_key,
                },
                "summary": summary,
                "description": self._build_adf_description(description) if description else None,
                "issuetype": {
                    "name": issue_type,
                },
                "labels": labels,
            }
        }

        # Remove description key entirely if not provided to avoid ADF validation errors
        if payload["fields"]["description"] is None:
            del payload["fields"]["description"]

        return self._client.create_issue(payload)
