from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.execution_status import ExecutionStatus
from ..models.recovery_uncertainty import RecoveryUncertainty
from ..types import UNSET, Unset

T = TypeVar("T", bound="RecoveryAttempt")


@_attrs_define
class RecoveryAttempt:
    """
    Attributes:
        execution_id (int):
        reason (RecoveryUncertainty):
        status (ExecutionStatus):
        task (str):
        updated (datetime.datetime):
        will_retry_task (bool):
        item_index (int | None | Unset): Zero-based item or batch ordinal for an iteration attempt.
    """

    execution_id: int
    reason: RecoveryUncertainty
    status: ExecutionStatus
    task: str
    updated: datetime.datetime
    will_retry_task: bool
    item_index: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        execution_id = self.execution_id

        reason = self.reason.value

        status = self.status.value

        task = self.task

        updated = self.updated.isoformat()

        will_retry_task = self.will_retry_task

        item_index: int | None | Unset
        if isinstance(self.item_index, Unset):
            item_index = UNSET
        else:
            item_index = self.item_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "execution_id": execution_id,
                "reason": reason,
                "status": status,
                "task": task,
                "updated": updated,
                "will_retry_task": will_retry_task,
            }
        )
        if item_index is not UNSET:
            field_dict["item_index"] = item_index

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        execution_id = d.pop("execution_id")

        reason = RecoveryUncertainty(d.pop("reason"))

        status = ExecutionStatus(d.pop("status"))

        task = d.pop("task")

        updated = datetime.datetime.fromisoformat(d.pop("updated"))

        will_retry_task = d.pop("will_retry_task")

        def _parse_item_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        item_index = _parse_item_index(d.pop("item_index", UNSET))

        recovery_attempt = cls(
            execution_id=execution_id,
            reason=reason,
            status=status,
            task=task,
            updated=updated,
            will_retry_task=will_retry_task,
            item_index=item_index,
        )

        recovery_attempt.additional_properties = d
        return recovery_attempt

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
