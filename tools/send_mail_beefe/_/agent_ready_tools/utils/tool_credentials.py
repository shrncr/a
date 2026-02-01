from typing import Optional

from ibm_watsonx_orchestrate.agent_builder.connections.types import (
    ConnectionType,
    ExpectedCredentials,
)

from agent_ready_tools.clients.clients_enums import AccessLevel
from agent_ready_tools.utils.systems import Systems
from agent_ready_tools.utils.tool_cred_utils import (
    InvalidConnectionSubCategoryError,
    UnsupportedConnectionSubCategoryError,
)

# Assigned suffix for domain agents published by IBM in SaaS catalogs.
IBM_PUBLISHER_SUFFIX = "_ibm_184bdbd3"


def published_app_id(app_id: str, suffix: str = IBM_PUBLISHER_SUFFIX) -> str:
    """Returns the given app_id with the given suffix appended."""
    return app_id + suffix


### Connection Constants
ADOBE_WORKFRONT_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("adobe_workfront_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

AMAZON_S3_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("amazon_s3_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

BOX_CONNECTIONS = [
    ExpectedCredentials(app_id=published_app_id("box_key_value"), type=ConnectionType.KEY_VALUE),
]

GOOGLE_CONNECTIONS = [
    ExpectedCredentials(app_id=published_app_id("google_key_value"), type=ConnectionType.KEY_VALUE),
]

COUPA_CONNECTIONS = [
    ExpectedCredentials(app_id=published_app_id("coupa_key_value"), type=ConnectionType.KEY_VALUE),
]

JIRA_CONNECTIONS = [
    ExpectedCredentials(app_id=published_app_id("jira_basic"), type=ConnectionType.BASIC_AUTH),
    ExpectedCredentials(app_id=published_app_id("jira_key_value"), type=ConnectionType.KEY_VALUE),
]

MICROSOFT_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("microsoft_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

MILVUS_CIO_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("milvus_cio_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

ORACLE_HCM_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("oracle_hcm_basic"), type=ConnectionType.BASIC_AUTH
    ),
    ExpectedCredentials(
        app_id=published_app_id("oracle_hcm_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

SALESFORCE_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("salesforce_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

SAP_SUCCESSFACTORS_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("sap_successfactors_basic"), type=ConnectionType.BASIC_AUTH
    ),
    ExpectedCredentials(
        app_id=published_app_id("sap_successfactors_key_value"), type=ConnectionType.KEY_VALUE
    ),
]


SEISMIC_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("seismic_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

SERVICENOW_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("servicenow_bearer"), type=ConnectionType.BEARER_TOKEN
    ),
    ExpectedCredentials(
        app_id=published_app_id("servicenow_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

SLACK_CONNECTIONS = [
    ExpectedCredentials(app_id=published_app_id("slack_bearer"), type=ConnectionType.BEARER_TOKEN),
    ExpectedCredentials(app_id=published_app_id("slack_key_value"), type=ConnectionType.KEY_VALUE),
]

WATSONX_AI_CONNECTIONS = [
    ExpectedCredentials(
        app_id=published_app_id("watsonx_ai_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

WORKDAY_BASE_CONNECTION = ExpectedCredentials(
    app_id=published_app_id("workday_base_key_value"), type=ConnectionType.KEY_VALUE
)

WORKDAY_EMPLOYEE_CONNECTIONS = [
    WORKDAY_BASE_CONNECTION,
    ExpectedCredentials(
        app_id=published_app_id("workday_employee_key_value"), type=ConnectionType.KEY_VALUE
    ),
]

WORKDAY_MANAGER_CONNECTIONS = [
    WORKDAY_BASE_CONNECTION,
    ExpectedCredentials(
        app_id=published_app_id("workday_manager_key_value"), type=ConnectionType.KEY_VALUE
    ),
]


def get_expected_credentials(
    system: Systems, sub_category: Optional[str] = None
) -> Optional[ExpectedCredentials]:
    """
    Returns the required ExpectedCredentials configuration for a given system's tools.

    :param system: The system to return connections for.
    :param sub_category: A specific sub-category of creds for the given system.
    :return: The ExpectedCredentials for the system.
    """
    if system == Systems.ADOBEWORKFRONT:
        return ADOBE_WORKFRONT_CONNECTIONS
    elif system == Systems.AMAZON_S3:
        return AMAZON_S3_CONNECTIONS
    elif system == Systems.BOX:
        return BOX_CONNECTIONS
    elif system == Systems.GOOGLE:
        return GOOGLE_CONNECTIONS
    elif system == Systems.COUPA:
        return COUPA_CONNECTIONS
    elif system == Systems.JIRA:
        return JIRA_CONNECTIONS
    elif system == Systems.MICROSOFT:
        return MICROSOFT_CONNECTIONS
    elif system == Systems.ORACLE_HCM:
        return ORACLE_HCM_CONNECTIONS
    elif system == Systems.SALESFORCE:
        return SALESFORCE_CONNECTIONS
    elif system == Systems.SAP_SUCCESSFACTORS:
        return SAP_SUCCESSFACTORS_CONNECTIONS
    elif system == Systems.SEISMIC:
        return SEISMIC_CONNECTIONS
    elif system == Systems.SERVICENOW:
        return SERVICENOW_CONNECTIONS
    elif system == Systems.SLACK:
        return SLACK_CONNECTIONS
    elif system == Systems.WORKDAY:
        if sub_category not in AccessLevel:
            raise InvalidConnectionSubCategoryError(system, sub_category, AccessLevel)
        elif sub_category == AccessLevel.EMPLOYEE:
            return WORKDAY_EMPLOYEE_CONNECTIONS
        elif sub_category == AccessLevel.MANAGER:
            return WORKDAY_MANAGER_CONNECTIONS
        raise UnsupportedConnectionSubCategoryError(system, sub_category)
    return None
