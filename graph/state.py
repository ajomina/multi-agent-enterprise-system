from typing import TypedDict


class EnterpriseState(TypedDict, total=False):

    query: str

    research: str

    analysis: str

    report: str

    review: dict

    created_at: str

    workflow_id: str