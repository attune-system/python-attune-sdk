from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_dashboard_launcher_schema_response_200 import (
    GetDashboardLauncherSchemaResponse200,
)
from ...types import Response


def _get_kwargs(
    action_ref: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/dashboards/action-schema/{action_ref}".format(
            action_ref=quote(str(action_ref), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetDashboardLauncherSchemaResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDashboardLauncherSchemaResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | GetDashboardLauncherSchemaResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    action_ref: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | GetDashboardLauncherSchemaResponse200]:
    """
    Args:
        action_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetDashboardLauncherSchemaResponse200]
    """

    kwargs = _get_kwargs(
        action_ref=action_ref,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    action_ref: str,
    *,
    client: AuthenticatedClient,
) -> Any | GetDashboardLauncherSchemaResponse200 | None:
    """
    Args:
        action_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetDashboardLauncherSchemaResponse200
    """

    return sync_detailed(
        action_ref=action_ref,
        client=client,
    ).parsed


async def asyncio_detailed(
    action_ref: str,
    *,
    client: AuthenticatedClient,
) -> Response[Any | GetDashboardLauncherSchemaResponse200]:
    """
    Args:
        action_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetDashboardLauncherSchemaResponse200]
    """

    kwargs = _get_kwargs(
        action_ref=action_ref,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    action_ref: str,
    *,
    client: AuthenticatedClient,
) -> Any | GetDashboardLauncherSchemaResponse200 | None:
    """
    Args:
        action_ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetDashboardLauncherSchemaResponse200
    """

    return (
        await asyncio_detailed(
            action_ref=action_ref,
            client=client,
        )
    ).parsed
