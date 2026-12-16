from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.preview_workflow_recovery_response_200 import (
    PreviewWorkflowRecoveryResponse200,
)
from ...models.workflow_recovery_preview_request import WorkflowRecoveryPreviewRequest
from ...types import Response


def _get_kwargs(
    id: int,
    *,
    body: WorkflowRecoveryPreviewRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/executions/{id}/workflow-recovery/preview".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PreviewWorkflowRecoveryResponse200 | None:
    if response.status_code == 200:
        response_200 = PreviewWorkflowRecoveryResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PreviewWorkflowRecoveryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    body: WorkflowRecoveryPreviewRequest,
) -> Response[Any | PreviewWorkflowRecoveryResponse200]:
    """
    Args:
        id (int):
        body (WorkflowRecoveryPreviewRequest): A read-only workflow recovery preview, optionally
            scoped to a proposed task.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PreviewWorkflowRecoveryResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient,
    body: WorkflowRecoveryPreviewRequest,
) -> Any | PreviewWorkflowRecoveryResponse200 | None:
    """
    Args:
        id (int):
        body (WorkflowRecoveryPreviewRequest): A read-only workflow recovery preview, optionally
            scoped to a proposed task.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PreviewWorkflowRecoveryResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    body: WorkflowRecoveryPreviewRequest,
) -> Response[Any | PreviewWorkflowRecoveryResponse200]:
    """
    Args:
        id (int):
        body (WorkflowRecoveryPreviewRequest): A read-only workflow recovery preview, optionally
            scoped to a proposed task.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PreviewWorkflowRecoveryResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient,
    body: WorkflowRecoveryPreviewRequest,
) -> Any | PreviewWorkflowRecoveryResponse200 | None:
    """
    Args:
        id (int):
        body (WorkflowRecoveryPreviewRequest): A read-only workflow recovery preview, optionally
            scoped to a proposed task.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PreviewWorkflowRecoveryResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
