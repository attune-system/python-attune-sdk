from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReconciliationChallenge")


@_attrs_define
class ReconciliationChallenge:
    """
    Attributes:
        account (str):
        challenge (str):
        execution_id (int):
        operation (str):
        item_index (int | None | Unset): Zero-based ordinal when the statement covers an item or a whole batch.
    """

    account: str
    challenge: str
    execution_id: int
    operation: str
    item_index: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account = self.account

        challenge = self.challenge

        execution_id = self.execution_id

        operation = self.operation

        item_index: int | None | Unset
        if isinstance(self.item_index, Unset):
            item_index = UNSET
        else:
            item_index = self.item_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account": account,
                "challenge": challenge,
                "execution_id": execution_id,
                "operation": operation,
            }
        )
        if item_index is not UNSET:
            field_dict["item_index"] = item_index

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        account = d.pop("account")

        challenge = d.pop("challenge")

        execution_id = d.pop("execution_id")

        operation = d.pop("operation")

        def _parse_item_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        item_index = _parse_item_index(d.pop("item_index", UNSET))

        reconciliation_challenge = cls(
            account=account,
            challenge=challenge,
            execution_id=execution_id,
            operation=operation,
            item_index=item_index,
        )

        reconciliation_challenge.additional_properties = d
        return reconciliation_challenge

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
