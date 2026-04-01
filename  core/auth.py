from dataclasses import dataclass
from TIPCommon import extract_script_param


@dataclass
class SessionAuthenticationParameters:
    api_root: str
    username: str
    api_token: str
    verify_ssl: bool


def get_auth_params(siemplify) -> SessionAuthenticationParameters:
    """
    Extracts integration-level credentials from the Chronicle SOAR global
    configuration using the Siemplify framework helper.
    """
    api_root = extract_script_param(
        siemplify=siemplify,
        input_dictionary=siemplify.parameters,
        param_name="API Root",
        is_mandatory=True,
        print_value=True,
    )

    username = extract_script_param(
        siemplify=siemplify,
        input_dictionary=siemplify.parameters,
        param_name="Username",
        is_mandatory=True,
        print_value=True,
    )

    # print_value=False to prevent the token from appearing in logs
    api_token = extract_script_param(
        siemplify=siemplify,
        input_dictionary=siemplify.parameters,
        param_name="API Token",
        is_mandatory=True,
        print_value=False,
    )

    verify_ssl_raw = extract_script_param(
        siemplify=siemplify,
        input_dictionary=siemplify.parameters,
        param_name="Verify SSL",
        is_mandatory=False,
        print_value=True,
        default_value="true",
    )
    verify_ssl = verify_ssl_raw.strip().lower() == "true"

    return SessionAuthenticationParameters(
        api_root=api_root.rstrip("/"),
        username=username,
        api_token=api_token,
        verify_ssl=verify_ssl,
    )
