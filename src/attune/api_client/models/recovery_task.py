from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecoveryTask")


@_attrs_define
class RecoveryTask:
    """
    Attributes:
        action_ref (str):
        externally_verified (bool):
        output_paths (list[str]):
        release_digest (str):
        release_id (int):
        task (str):
        reused_batch_count (int | None | Unset): Completed ordinals reused by a resumed iteration.
        reused_execution_id (int | None | Unset):
        startup_batch_count (int | None | Unset): Number of independently dispatched items or batches in a resumed
            iteration.
        startup_retry_count (int | None | Unset): Fresh retry allowance for a task dispatched at recovery startup.
        transition_execution_id (int | None | Unset):
        transition_output_paths (list[str] | Unset):
    """

    action_ref: str
    externally_verified: bool
    output_paths: list[str]
    release_digest: str
    release_id: int
    task: str
    reused_batch_count: int | None | Unset = UNSET
    reused_execution_id: int | None | Unset = UNSET
    startup_batch_count: int | None | Unset = UNSET
    startup_retry_count: int | None | Unset = UNSET
    transition_execution_id: int | None | Unset = UNSET
    transition_output_paths: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action_ref = self.action_ref

        externally_verified = self.externally_verified

        output_paths = self.output_paths

        release_digest = self.release_digest

        release_id = self.release_id

        task = self.task

        reused_batch_count: int | None | Unset
        if isinstance(self.reused_batch_count, Unset):
            reused_batch_count = UNSET
        else:
            reused_batch_count = self.reused_batch_count

        reused_execution_id: int | None | Unset
        if isinstance(self.reused_execution_id, Unset):
            reused_execution_id = UNSET
        else:
            reused_execution_id = self.reused_execution_id

        startup_batch_count: int | None | Unset
        if isinstance(self.startup_batch_count, Unset):
            startup_batch_count = UNSET
        else:
            startup_batch_count = self.startup_batch_count

        startup_retry_count: int | None | Unset
        if isinstance(self.startup_retry_count, Unset):
            startup_retry_count = UNSET
        else:
            startup_retry_count = self.startup_retry_count

        transition_execution_id: int | None | Unset
        if isinstance(self.transition_execution_id, Unset):
            transition_execution_id = UNSET
        else:
            transition_execution_id = self.transition_execution_id

        transition_output_paths: list[str] | Unset = UNSET
        if not isinstance(self.transition_output_paths, Unset):
            transition_output_paths = self.transition_output_paths

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action_ref": action_ref,
                "externally_verified": externally_verified,
                "output_paths": output_paths,
                "release_digest": release_digest,
                "release_id": release_id,
                "task": task,
            }
        )
        if reused_batch_count is not UNSET:
            field_dict["reused_batch_count"] = reused_batch_count
        if reused_execution_id is not UNSET:
            field_dict["reused_execution_id"] = reused_execution_id
        if startup_batch_count is not UNSET:
            field_dict["startup_batch_count"] = startup_batch_count
        if startup_retry_count is not UNSET:
            field_dict["startup_retry_count"] = startup_retry_count
        if transition_execution_id is not UNSET:
            field_dict["transition_execution_id"] = transition_execution_id
        if transition_output_paths is not UNSET:
            field_dict["transition_output_paths"] = transition_output_paths

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        action_ref = d.pop("action_ref")

        externally_verified = d.pop("externally_verified")

        output_paths = cast(list[str], d.pop("output_paths"))

        release_digest = d.pop("release_digest")

        release_id = d.pop("release_id")

        task = d.pop("task")

        def _parse_reused_batch_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reused_batch_count = _parse_reused_batch_count(
            d.pop("reused_batch_count", UNSET)
        )

        def _parse_reused_execution_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reused_execution_id = _parse_reused_execution_id(
            d.pop("reused_execution_id", UNSET)
        )

        def _parse_startup_batch_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        startup_batch_count = _parse_startup_batch_count(
            d.pop("startup_batch_count", UNSET)
        )

        def _parse_startup_retry_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        startup_retry_count = _parse_startup_retry_count(
            d.pop("startup_retry_count", UNSET)
        )

        def _parse_transition_execution_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        transition_execution_id = _parse_transition_execution_id(
            d.pop("transition_execution_id", UNSET)
        )

        transition_output_paths = cast(
            list[str], d.pop("transition_output_paths", UNSET)
        )

        recovery_task = cls(
            action_ref=action_ref,
            externally_verified=externally_verified,
            output_paths=output_paths,
            release_digest=release_digest,
            release_id=release_id,
            task=task,
            reused_batch_count=reused_batch_count,
            reused_execution_id=reused_execution_id,
            startup_batch_count=startup_batch_count,
            startup_retry_count=startup_retry_count,
            transition_execution_id=transition_execution_id,
            transition_output_paths=transition_output_paths,
        )

        recovery_task.additional_properties = d
        return recovery_task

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
