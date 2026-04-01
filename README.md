# Jira Intern Project

A Google Chronicle SOAR integration for Jira Cloud. Allows SOAR playbooks to interact with Jira via the Jira Cloud REST API v3.

## Prerequisites

- Python 3.10+
- Access to a Jira Cloud instance
- A Jira API token ([generate one here](https://id.atlassian.com/manage-profile/security/api-tokens))

## Configuration

The integration requires the following parameters, configured in the Chronicle SOAR global settings:

| Parameter | Description | Required |
|-----------|-------------|----------|
| API Root | Base URL of your Jira instance (e.g. `https://your-domain.atlassian.net`) | Yes |
| Username | Your Jira account email address | Yes |
| API Token | Your Jira API token | Yes |

## Project Structure

```
.
├── definition.yaml         # Integration metadata and parameter definitions
├── actions/
│   ├── CreateIssue.py      # Action entrypoint
│   └── CreateIssue.yaml    # Action metadata and parameter definitions
└── core/
    ├── auth.py             # Extracts and validates integration credentials
    ├── manager.py          # Business logic layer (payload building)
    └── api/
        └── api_client.py   # HTTP client for Jira Cloud REST API v3
```

## Actions

### CreateIssue

Creates a new issue in a specified Jira project.

| Parameter | Description | Required |
|-----------|-------------|----------|
| Project Key | The Jira project key (e.g. `PROJ`) | Yes |
| Summary | One-line summary of the issue | Yes |
| Issue Type | Type of issue: `Bug`, `Task`, `Story`, etc. | Yes |
| Description | Detailed description (rendered as ADF) | No |
| Labels | Comma-separated labels (e.g. `security,soar,alert`) | No |

Returns a JSON result with the created issue's `id`, `key`, and `self` URL.
