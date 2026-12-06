from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dashboard_launch_request import DashboardLaunchRequest
from ...models.execute_dashboard_launcher_response_201 import (
    ExecuteDashboardLauncherResponse201,
)
from ...types import Response


def _get_kwargs(
    ref: str,
    card_id: str,
    *,
    body: DashboardLaunchRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/dashboards/{ref}/cards/{card_id}/execute".format(
            ref=quote(str(ref), safe=""),
            card_id=quote(str(card_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ExecuteDashboardLauncherResponse201 | None:
    if response.status_code == 201:
        response_201 = ExecuteDashboardLauncherResponse201.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 422:
        response_422 = cast(Any, None)
        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ExecuteDashboardLauncherResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    card_id: str,
    *,
    client: AuthenticatedClient,
    body: DashboardLaunchRequest,
) -> Response[Any | ExecuteDashboardLauncherResponse201]:
    """
    Args:
        ref (str):
        card_id (str):
        body (DashboardLaunchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecuteDashboardLauncherResponse201]
    """

    kwargs = _get_kwargs(
        ref=ref,
        card_id=card_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ref: str,
    card_id: str,
    *,
    client: AuthenticatedClient,
    body: DashboardLaunchRequest,
) -> Any | ExecuteDashboardLauncherResponse201 | None:
    """
    Args:
        ref (str):
        card_id (str):
        body (DashboardLaunchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecuteDashboardLauncherResponse201
    """

    return sync_detailed(
        ref=ref,
        card_id=card_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ref: str,
    card_id: str,
    *,
    client: AuthenticatedClient,
    body: DashboardLaunchRequest,
) -> Response[Any | ExecuteDashboardLauncherResponse201]:
    """
    Args:
        ref (str):
        card_id (str):
        body (DashboardLaunchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecuteDashboardLauncherResponse201]
    """

    kwargs = _get_kwargs(
        ref=ref,
        card_id=card_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ref: str,
    card_id: str,
    *,
    client: AuthenticatedClient,
    body: DashboardLaunchRequest,
) -> Any | ExecuteDashboardLauncherResponse201 | None:
    """
    Args:
        ref (str):
        card_id (str):
        body (DashboardLaunchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecuteDashboardLauncherResponse201
    """

    return (
        await asyncio_detailed(
            ref=ref,
            card_id=card_id,
            client=client,
            body=body,
        )
    ).parsed
