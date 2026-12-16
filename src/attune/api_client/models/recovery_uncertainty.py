from enum import Enum


class RecoveryUncertainty(str, Enum):
    ABANDONED = "abandoned"
    APPROVAL_REQUEST_REISSUED = "approval_request_reissued"
    OUTCOME_UNVERIFIED = "outcome_unverified"
    TIMED_OUT = "timed_out"

    def __str__(self) -> str:
        return str(self.value)
