from SiemplifyAction import SiemplifyAction
from SiemplifyUtils import output_handler
from TIPCommon import extract_script_param

from core.auth import get_auth_params
from core.manager import JiraManager

INTEGRATION_NAME = "Jira"
ACTION_NAME = "CreateIssue"


@output_handler
def main():
    siemplify = SiemplifyAction()
    siemplify.script_name = ACTION_NAME
    siemplify.LOGGER.info(f"--- Starting Action: {ACTION_NAME} ---")

    # --- Extract auth params from integration global config ---
    auth_params = get_auth_params(siemplify)

    # --- Extract action-level parameters ---
    project_key = extract_script_param(
        siemplify=siemplify,
        input_dictionary=siemplify.parameters,
        param_name="Project Key",
        is_mandatory=True,
        print_value=True,
    )

    summary = extract_script_param(
        siemplify=siemplify,
        input_dictionary=siemplify.parameters,
        param_name="Summary",
        is_mandatory=True,
        print_value=True,
    )

    description = extract_script_param(
        siemplify=siemplify,
        input_dictionary=siemplify.parameters,
        param_name="Description",
        is_mandatory=False,
        print_value=True,
        default_value="",
    )

    issue_type = extract_script_param(
        siemplify=siemplify,
        input_dictionary=siemplify.parameters,
        param_name="Issue Type",
        is_mandatory=True,
        print_value=True,
        default_value="Task",
    )

    labels = extract_script_param(
        siemplify=siemplify,
        input_dictionary=siemplify.parameters,
        param_name="Labels",
        is_mandatory=False,
        print_value=True,
        default_value="",
    )

    # --- Execute ---
    try:
        manager = JiraManager(auth_params)
        result = manager.create_issue(
            project_key=project_key,
            summary=summary,
            description=description,
            issue_type=issue_type,
            labels_str=labels,
        )

        issue_key = result.get("key", "UNKNOWN")
        siemplify.LOGGER.info(f"Successfully created Jira issue: {issue_key}")

        siemplify.result.add_result_json(result)
        siemplify.end(
            f"Successfully created Jira issue: {issue_key}",
            issue_key,
        )

    except Exception as e:
        siemplify.LOGGER.error(f"Action failed: {e}")
        siemplify.end(f"Failed to create Jira issue: {e}", "false")


if __name__ == "__main__":
    main()
