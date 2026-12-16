from enum import Enum


class RecoveryUnavailable(str, Enum):
    ALREADY_ADMITTED = "already_admitted"
    ATTEMPT_STILL_UNSETTLED = "attempt_still_unsettled"
    AUTHORITY_UNAVAILABLE = "authority_unavailable"
    CANCELLATION_BOUNDARY_UNPROVEN = "cancellation_boundary_unproven"
    CANCELLATION_PENDING = "cancellation_pending"
    CANCELLED = "cancelled"
    EVIDENCE_NOT_VISIBLE = "evidence_not_visible"
    FAILURE_BEFORE_DISPATCH = "failure_before_dispatch"
    INCOMPLETE_ATTEMPTS = "incomplete_attempts"
    INVALID_RECONCILIATION = "invalid_reconciliation"
    NOT_FAILED = "not_failed"
    NO_REMAINING_TASKS = "no_remaining_tasks"
    QUEUE_LEASE_UNAVAILABLE = "queue_lease_unavailable"
    RECONCILIATION_REQUIRED = "reconciliation_required"
    UNAVAILABLE_BINDING = "unavailable_binding"
    UNAVAILABLE_VALUES = "unavailable_values"
    UNSUPPORTED_GRAPH = "unsupported_graph"
    UNSUPPORTED_SOURCE = "unsupported_source"
    WRONG_TASK = "wrong_task"

    def __str__(self) -> str:
        return str(self.value)
