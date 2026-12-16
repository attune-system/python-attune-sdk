from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.recovery_unavailable import RecoveryUnavailable
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reconciliation_challenge import ReconciliationChallenge
    from ..models.recovery_attempt import RecoveryAttempt
    from ..models.recovery_task import RecoveryTask


T = TypeVar("T", bound="PreviewWorkflowRecoveryResponse200Data")


@_attrs_define
class PreviewWorkflowRecoveryResponse200Data:
    """
    Attributes:
        reconciliation_challenges (list[ReconciliationChallenge]):
        reused_input_paths (list[str]):
        tasks (list[RecoveryTask]):
        uncertain_attempts (list[RecoveryAttempt]):
        active_release_id (int | None | Unset):
        idempotency_key (None | Unset | UUID):
        preview_token (None | str | Unset):
        queue_lease_expires_at (datetime.datetime | None | Unset):
        retry_count (int | None | Unset):
        selected_task (None | str | Unset):
        unavailable_reason (None | RecoveryUnavailable | Unset):
        workflow_release_digest (None | str | Unset):
        workflow_release_id (int | None | Unset):
    """

    reconciliation_challenges: list[ReconciliationChallenge]
    reused_input_paths: list[str]
    tasks: list[RecoveryTask]
    uncertain_attempts: list[RecoveryAttempt]
    active_release_id: int | None | Unset = UNSET
    idempotency_key: None | Unset | UUID = UNSET
    preview_token: None | str | Unset = UNSET
    queue_lease_expires_at: datetime.datetime | None | Unset = UNSET
    retry_count: int | None | Unset = UNSET
    selected_task: None | str | Unset = UNSET
    unavailable_reason: None | RecoveryUnavailable | Unset = UNSET
    workflow_release_digest: None | str | Unset = UNSET
    workflow_release_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reconciliation_challenges = []
        for reconciliation_challenges_item_data in self.reconciliation_challenges:
            reconciliation_challenges_item = (
                reconciliation_challenges_item_data.to_dict()
            )
            reconciliation_challenges.append(reconciliation_challenges_item)

        reused_input_paths = self.reused_input_paths

        tasks = []
        for tasks_item_data in self.tasks:
            tasks_item = tasks_item_data.to_dict()
            tasks.append(tasks_item)

        uncertain_attempts = []
        for uncertain_attempts_item_data in self.uncertain_attempts:
            uncertain_attempts_item = uncertain_attempts_item_data.to_dict()
            uncertain_attempts.append(uncertain_attempts_item)

        active_release_id: int | None | Unset
        if isinstance(self.active_release_id, Unset):
            active_release_id = UNSET
        else:
            active_release_id = self.active_release_id

        idempotency_key: None | str | Unset
        if isinstance(self.idempotency_key, Unset):
            idempotency_key = UNSET
        elif isinstance(self.idempotency_key, UUID):
            idempotency_key = str(self.idempotency_key)
        else:
            idempotency_key = self.idempotency_key

        preview_token: None | str | Unset
        if isinstance(self.preview_token, Unset):
            preview_token = UNSET
        else:
            preview_token = self.preview_token

        queue_lease_expires_at: None | str | Unset
        if isinstance(self.queue_lease_expires_at, Unset):
            queue_lease_expires_at = UNSET
        elif isinstance(self.queue_lease_expires_at, datetime.datetime):
            queue_lease_expires_at = self.queue_lease_expires_at.isoformat()
        else:
            queue_lease_expires_at = self.queue_lease_expires_at

        retry_count: int | None | Unset
        if isinstance(self.retry_count, Unset):
            retry_count = UNSET
        else:
            retry_count = self.retry_count

        selected_task: None | str | Unset
        if isinstance(self.selected_task, Unset):
            selected_task = UNSET
        else:
            selected_task = self.selected_task

        unavailable_reason: None | str | Unset
        if isinstance(self.unavailable_reason, Unset):
            unavailable_reason = UNSET
        elif isinstance(self.unavailable_reason, RecoveryUnavailable):
            unavailable_reason = self.unavailable_reason.value
        else:
            unavailable_reason = self.unavailable_reason

        workflow_release_digest: None | str | Unset
        if isinstance(self.workflow_release_digest, Unset):
            workflow_release_digest = UNSET
        else:
            workflow_release_digest = self.workflow_release_digest

        workflow_release_id: int | None | Unset
        if isinstance(self.workflow_release_id, Unset):
            workflow_release_id = UNSET
        else:
            workflow_release_id = self.workflow_release_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reconciliation_challenges": reconciliation_challenges,
                "reused_input_paths": reused_input_paths,
                "tasks": tasks,
                "uncertain_attempts": uncertain_attempts,
            }
        )
        if active_release_id is not UNSET:
            field_dict["active_release_id"] = active_release_id
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if preview_token is not UNSET:
            field_dict["preview_token"] = preview_token
        if queue_lease_expires_at is not UNSET:
            field_dict["queue_lease_expires_at"] = queue_lease_expires_at
        if retry_count is not UNSET:
            field_dict["retry_count"] = retry_count
        if selected_task is not UNSET:
            field_dict["selected_task"] = selected_task
        if unavailable_reason is not UNSET:
            field_dict["unavailable_reason"] = unavailable_reason
        if workflow_release_digest is not UNSET:
            field_dict["workflow_release_digest"] = workflow_release_digest
        if workflow_release_id is not UNSET:
            field_dict["workflow_release_id"] = workflow_release_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.reconciliation_challenge import ReconciliationChallenge
        from ..models.recovery_attempt import RecoveryAttempt
        from ..models.recovery_task import RecoveryTask

        d = dict(src_dict)
        reconciliation_challenges = []
        _reconciliation_challenges = d.pop("reconciliation_challenges")
        for reconciliation_challenges_item_data in _reconciliation_challenges:
            reconciliation_challenges_item = ReconciliationChallenge.from_dict(
                reconciliation_challenges_item_data
            )

            reconciliation_challenges.append(reconciliation_challenges_item)

        reused_input_paths = cast(list[str], d.pop("reused_input_paths"))

        tasks = []
        _tasks = d.pop("tasks")
        for tasks_item_data in _tasks:
            tasks_item = RecoveryTask.from_dict(tasks_item_data)

            tasks.append(tasks_item)

        uncertain_attempts = []
        _uncertain_attempts = d.pop("uncertain_attempts")
        for uncertain_attempts_item_data in _uncertain_attempts:
            uncertain_attempts_item = RecoveryAttempt.from_dict(
                uncertain_attempts_item_data
            )

            uncertain_attempts.append(uncertain_attempts_item)

        def _parse_active_release_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        active_release_id = _parse_active_release_id(d.pop("active_release_id", UNSET))

        def _parse_idempotency_key(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                idempotency_key_type_0 = UUID(data)

                return idempotency_key_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        idempotency_key = _parse_idempotency_key(d.pop("idempotency_key", UNSET))

        def _parse_preview_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        preview_token = _parse_preview_token(d.pop("preview_token", UNSET))

        def _parse_queue_lease_expires_at(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                queue_lease_expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return queue_lease_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        queue_lease_expires_at = _parse_queue_lease_expires_at(
            d.pop("queue_lease_expires_at", UNSET)
        )

        def _parse_retry_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retry_count = _parse_retry_count(d.pop("retry_count", UNSET))

        def _parse_selected_task(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        selected_task = _parse_selected_task(d.pop("selected_task", UNSET))

        def _parse_unavailable_reason(
            data: object,
        ) -> None | RecoveryUnavailable | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unavailable_reason_type_1 = RecoveryUnavailable(data)

                return unavailable_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecoveryUnavailable | Unset, data)

        unavailable_reason = _parse_unavailable_reason(
            d.pop("unavailable_reason", UNSET)
        )

        def _parse_workflow_release_digest(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workflow_release_digest = _parse_workflow_release_digest(
            d.pop("workflow_release_digest", UNSET)
        )

        def _parse_workflow_release_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        workflow_release_id = _parse_workflow_release_id(
            d.pop("workflow_release_id", UNSET)
        )

        preview_workflow_recovery_response_200_data = cls(
            reconciliation_challenges=reconciliation_challenges,
            reused_input_paths=reused_input_paths,
            tasks=tasks,
            uncertain_attempts=uncertain_attempts,
            active_release_id=active_release_id,
            idempotency_key=idempotency_key,
            preview_token=preview_token,
            queue_lease_expires_at=queue_lease_expires_at,
            retry_count=retry_count,
            selected_task=selected_task,
            unavailable_reason=unavailable_reason,
            workflow_release_digest=workflow_release_digest,
            workflow_release_id=workflow_release_id,
        )

        preview_workflow_recovery_response_200_data.additional_properties = d
        return preview_workflow_recovery_response_200_data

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
