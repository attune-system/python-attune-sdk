from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.get_dashboard_launcher_schema_response_200_data_defaults import (
        GetDashboardLauncherSchemaResponse200DataDefaults,
    )


T = TypeVar("T", bound="GetDashboardLauncherSchemaResponse200Data")


@_attrs_define
class GetDashboardLauncherSchemaResponse200Data:
    """
    Attributes:
        contract (Any):
        defaults (GetDashboardLauncherSchemaResponse200DataDefaults): Effective action defaults.
        secret_inputs (list[str]): Inputs that may contain secret material at any depth.
    """

    contract: Any
    defaults: GetDashboardLauncherSchemaResponse200DataDefaults
    secret_inputs: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract = self.contract

        defaults = self.defaults.to_dict()

        secret_inputs = self.secret_inputs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "contract": contract,
                "defaults": defaults,
                "secret_inputs": secret_inputs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_dashboard_launcher_schema_response_200_data_defaults import (
            GetDashboardLauncherSchemaResponse200DataDefaults,
        )

        d = dict(src_dict)
        contract = d.pop("contract")

        defaults = GetDashboardLauncherSchemaResponse200DataDefaults.from_dict(
            d.pop("defaults")
        )

        secret_inputs = cast(list[str], d.pop("secret_inputs"))

        get_dashboard_launcher_schema_response_200_data = cls(
            contract=contract,
            defaults=defaults,
            secret_inputs=secret_inputs,
        )

        get_dashboard_launcher_schema_response_200_data.additional_properties = d
        return get_dashboard_launcher_schema_response_200_data

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
