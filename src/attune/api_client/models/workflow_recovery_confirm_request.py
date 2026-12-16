from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkflowRecoveryConfirmRequest")


@_attrs_define
class WorkflowRecoveryConfirmRequest:
    """
    Attributes:
        acknowledged_attempts (list[int]):
        idempotency_key (UUID):
        preview_token (str):
        task (str):
        reconciliation (list[str] | Unset):
    """

    acknowledged_attempts: list[int]
    idempotency_key: UUID
    preview_token: str
    task: str
    reconciliation: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        acknowledged_attempts = self.acknowledged_attempts

        idempotency_key = str(self.idempotency_key)

        preview_token = self.preview_token

        task = self.task

        reconciliation: list[str] | Unset = UNSET
        if not isinstance(self.reconciliation, Unset):
            reconciliation = self.reconciliation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "acknowledged_attempts": acknowledged_attempts,
                "idempotency_key": idempotency_key,
                "preview_token": preview_token,
                "task": task,
            }
        )
        if reconciliation is not UNSET:
            field_dict["reconciliation"] = reconciliation

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        acknowledged_attempts = cast(list[int], d.pop("acknowledged_attempts"))

        idempotency_key = UUID(d.pop("idempotency_key"))

        preview_token = d.pop("preview_token")

        task = d.pop("task")

        reconciliation = cast(list[str], d.pop("reconciliation", UNSET))

        workflow_recovery_confirm_request = cls(
            acknowledged_attempts=acknowledged_attempts,
            idempotency_key=idempotency_key,
            preview_token=preview_token,
            task=task,
            reconciliation=reconciliation,
        )

        workflow_recovery_confirm_request.additional_properties = d
        return workflow_recovery_confirm_request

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
