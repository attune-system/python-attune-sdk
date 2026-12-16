from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pinned_workflow_task import PinnedWorkflowTask


T = TypeVar("T", bound="GetWorkflowRecoveryLineageResponse200Data")


@_attrs_define
class GetWorkflowRecoveryLineageResponse200Data:
    """
    Attributes:
        reused_tasks (list[str]):
        recovered_by (int | None | Unset):
        recovered_from (int | None | Unset):
        selected_task (None | str | Unset):
        tasks (list[PinnedWorkflowTask] | None | Unset):
    """

    reused_tasks: list[str]
    recovered_by: int | None | Unset = UNSET
    recovered_from: int | None | Unset = UNSET
    selected_task: None | str | Unset = UNSET
    tasks: list[PinnedWorkflowTask] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reused_tasks = self.reused_tasks

        recovered_by: int | None | Unset
        if isinstance(self.recovered_by, Unset):
            recovered_by = UNSET
        else:
            recovered_by = self.recovered_by

        recovered_from: int | None | Unset
        if isinstance(self.recovered_from, Unset):
            recovered_from = UNSET
        else:
            recovered_from = self.recovered_from

        selected_task: None | str | Unset
        if isinstance(self.selected_task, Unset):
            selected_task = UNSET
        else:
            selected_task = self.selected_task

        tasks: list[dict[str, Any]] | None | Unset
        if isinstance(self.tasks, Unset):
            tasks = UNSET
        elif isinstance(self.tasks, list):
            tasks = []
            for tasks_type_0_item_data in self.tasks:
                tasks_type_0_item = tasks_type_0_item_data.to_dict()
                tasks.append(tasks_type_0_item)

        else:
            tasks = self.tasks

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reused_tasks": reused_tasks,
            }
        )
        if recovered_by is not UNSET:
            field_dict["recovered_by"] = recovered_by
        if recovered_from is not UNSET:
            field_dict["recovered_from"] = recovered_from
        if selected_task is not UNSET:
            field_dict["selected_task"] = selected_task
        if tasks is not UNSET:
            field_dict["tasks"] = tasks

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pinned_workflow_task import PinnedWorkflowTask

        d = dict(src_dict)
        reused_tasks = cast(list[str], d.pop("reused_tasks"))

        def _parse_recovered_by(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        recovered_by = _parse_recovered_by(d.pop("recovered_by", UNSET))

        def _parse_recovered_from(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        recovered_from = _parse_recovered_from(d.pop("recovered_from", UNSET))

        def _parse_selected_task(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        selected_task = _parse_selected_task(d.pop("selected_task", UNSET))

        def _parse_tasks(data: object) -> list[PinnedWorkflowTask] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tasks_type_0 = []
                _tasks_type_0 = data
                for tasks_type_0_item_data in _tasks_type_0:
                    tasks_type_0_item = PinnedWorkflowTask.from_dict(
                        tasks_type_0_item_data
                    )

                    tasks_type_0.append(tasks_type_0_item)

                return tasks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PinnedWorkflowTask] | None | Unset, data)

        tasks = _parse_tasks(d.pop("tasks", UNSET))

        get_workflow_recovery_lineage_response_200_data = cls(
            reused_tasks=reused_tasks,
            recovered_by=recovered_by,
            recovered_from=recovered_from,
            selected_task=selected_task,
            tasks=tasks,
        )

        get_workflow_recovery_lineage_response_200_data.additional_properties = d
        return get_workflow_recovery_lineage_response_200_data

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
