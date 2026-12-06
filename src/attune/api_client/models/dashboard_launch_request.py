from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_launch_request_parameters import (
        DashboardLaunchRequestParameters,
    )


T = TypeVar("T", bound="DashboardLaunchRequest")


@_attrs_define
class DashboardLaunchRequest:
    """
    Attributes:
        dashboard_id (int): ID of the dashboard shown to the caller.
        expected_revision (int): Revision shown to the caller. Stale cards must be reloaded before launch.
        parameters (DashboardLaunchRequestParameters | Unset): Values supplied for primary and advanced inputs. The
            server supplies saved values.
    """

    dashboard_id: int
    expected_revision: int
    parameters: DashboardLaunchRequestParameters | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        dashboard_id = self.dashboard_id

        expected_revision = self.expected_revision

        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dashboard_id": dashboard_id,
                "expected_revision": expected_revision,
            }
        )
        if parameters is not UNSET:
            field_dict["parameters"] = parameters

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dashboard_launch_request_parameters import (
            DashboardLaunchRequestParameters,
        )

        d = dict(src_dict)
        dashboard_id = d.pop("dashboard_id")

        expected_revision = d.pop("expected_revision")

        _parameters = d.pop("parameters", UNSET)
        parameters: DashboardLaunchRequestParameters | Unset
        if isinstance(_parameters, Unset):
            parameters = UNSET
        else:
            parameters = DashboardLaunchRequestParameters.from_dict(_parameters)

        dashboard_launch_request = cls(
            dashboard_id=dashboard_id,
            expected_revision=expected_revision,
            parameters=parameters,
        )

        return dashboard_launch_request
