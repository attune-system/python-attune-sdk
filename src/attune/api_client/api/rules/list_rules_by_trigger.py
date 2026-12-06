from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_response_rule_summary import PaginatedResponseRuleSummary
from ...types import UNSET, Response, Unset


def _get_kwargs(
    trigger_ref: str,
    *,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    x_attune_accept_partial_sensor_rules: bool | None | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_attune_accept_partial_sensor_rules, Unset):
        headers["X-Attune-Accept-Partial-Sensor-Rules"] = (
            x_attune_accept_partial_sensor_rules
        )

    params: dict[str, Any] = {}

    params["page"] = page

    params["page_size"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/triggers/{trigger_ref}/rules".format(
            trigger_ref=quote(str(trigger_ref), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedResponseRuleSummary | None:
    if response.status_code == 200:
        response_200 = PaginatedResponseRuleSummary.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PaginatedResponseRuleSummary]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trigger_ref: str,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    x_attune_accept_partial_sensor_rules: bool | None | Unset = UNSET,
) -> Response[Any | PaginatedResponseRuleSummary]:
    """List rules by trigger reference

    Args:
        trigger_ref (str):
        page (int | Unset):
        page_size (int | Unset):
        x_attune_accept_partial_sensor_rules (bool | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedResponseRuleSummary]
    """

    kwargs = _get_kwargs(
        trigger_ref=trigger_ref,
        page=page,
        page_size=page_size,
        x_attune_accept_partial_sensor_rules=x_attune_accept_partial_sensor_rules,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    trigger_ref: str,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    x_attune_accept_partial_sensor_rules: bool | None | Unset = UNSET,
) -> Any | PaginatedResponseRuleSummary | None:
    """List rules by trigger reference

    Args:
        trigger_ref (str):
        page (int | Unset):
        page_size (int | Unset):
        x_attune_accept_partial_sensor_rules (bool | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedResponseRuleSummary
    """

    return sync_detailed(
        trigger_ref=trigger_ref,
        client=client,
        page=page,
        page_size=page_size,
        x_attune_accept_partial_sensor_rules=x_attune_accept_partial_sensor_rules,
    ).parsed


async def asyncio_detailed(
    trigger_ref: str,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    x_attune_accept_partial_sensor_rules: bool | None | Unset = UNSET,
) -> Response[Any | PaginatedResponseRuleSummary]:
    """List rules by trigger reference

    Args:
        trigger_ref (str):
        page (int | Unset):
        page_size (int | Unset):
        x_attune_accept_partial_sensor_rules (bool | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedResponseRuleSummary]
    """

    kwargs = _get_kwargs(
        trigger_ref=trigger_ref,
        page=page,
        page_size=page_size,
        x_attune_accept_partial_sensor_rules=x_attune_accept_partial_sensor_rules,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trigger_ref: str,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    page_size: int | Unset = UNSET,
    x_attune_accept_partial_sensor_rules: bool | None | Unset = UNSET,
) -> Any | PaginatedResponseRuleSummary | None:
    """List rules by trigger reference

    Args:
        trigger_ref (str):
        page (int | Unset):
        page_size (int | Unset):
        x_attune_accept_partial_sensor_rules (bool | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedResponseRuleSummary
    """

    return (
        await asyncio_detailed(
            trigger_ref=trigger_ref,
            client=client,
            page=page,
            page_size=page_size,
            x_attune_accept_partial_sensor_rules=x_attune_accept_partial_sensor_rules,
        )
    ).parsed
