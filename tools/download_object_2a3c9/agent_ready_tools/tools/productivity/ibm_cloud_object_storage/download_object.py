
from pathlib import Path
import sys

test_dir = Path(__file__).parent
BASE_DIR = 'agent_ready_tools'
MAX_DEPTH = 10

while test_dir.name != BASE_DIR:
    test_dir = test_dir.parent
    MAX_DEPTH -= 1
    if MAX_DEPTH == 0:
        raise RecursionError(f"'{BASE_DIR}' not found in path: {__file__}")
parent_path = test_dir.parent.resolve()

sys.path.append(str(parent_path))
    
from http import HTTPStatus
from typing import Any, Union

from ibm_watsonx_orchestrate.agent_builder.tools import ToolPermission, tool
from requests.exceptions import HTTPError

from agent_ready_tools.clients.ibm_cos_client import get_ibm_cos_client
from agent_ready_tools.utils.tool_credentials import IBM_COS_CONNECTIONS


@tool(expected_credentials=IBM_COS_CONNECTIONS, permission=ToolPermission.READ_ONLY)
def download_object(bucket_name: str, object_key: str) -> Union[bytes, dict[str, Any]]:
    """
    Downloads an object from IBM Cloud Object Storage and returns it as a downloadable file.

    Args:
        bucket_name: The name of the bucket in IBM Cloud Storage.
        object_key: The key of the object to download.

    Returns:
        The content of the object as bytes.
    """
    assert bucket_name, "Bucket name is missing"
    assert object_key, "Object key is missing"

    try:
        client = get_ibm_cos_client()
        response = client.download_object(bucket_name=bucket_name, object_key=object_key)
        content = response.get("content")

        if content is None:
            return {
                "http_code": HTTPStatus.INTERNAL_SERVER_ERROR.value,
                "error_message": "No content found in the response.",
            }

        return content

    except HTTPError as http_err:
        try:
            error_response = http_err.response.json()
            error_message = error_response.get("error", {}).get("message", "HTTP error occurred.")
        except (ValueError, AttributeError):
            error_message = http_err.response.text or str(http_err)

        return {"http_code": http_err.response.status_code, "error_message": error_message}

    except Exception as e:  # pylint: disable=broad-except
        return {"http_code": HTTPStatus.INTERNAL_SERVER_ERROR.value, "error_message": str(e)}
