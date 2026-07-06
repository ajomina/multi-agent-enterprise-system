from datetime import datetime
import uuid

from graph.workflow import workflow


def main():

    print("\nMULTI AGENT ENTERPRISE SYSTEM\n")

    query = input(
        "Enter your query: "
    )

    workflow_id = str(
        uuid.uuid4()
    )[:8]

    created_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    result = workflow.invoke(

        {
            "query": query,

            "workflow_id": workflow_id,

            "created_at": created_at

        }

    )

    print("\n")
    print("=" * 60)
    print("WORKFLOW DETAILS")
    print("=" * 60)

    print(
        f"Workflow ID : {result['workflow_id']}"
    )

    print(
        f"Created At  : {result['created_at']}"
    )

    print("\n")
    print("=" * 60)
    print("RESEARCH AGENT")
    print("=" * 60)

    print(
        result["research"]
    )

    print("\n")
    print("=" * 60)
    print("ANALYST AGENT")
    print("=" * 60)

    print(
        result["analysis"]
    )

    print("\n")
    print("=" * 60)
    print("REPORTING AGENT")
    print("=" * 60)

    print(
        result["report"]
    )

    print("\n")
    print("=" * 60)
    print("REVIEW AGENT")
    print("=" * 60)

    review = result["review"]

    print(
        f"Status : {review['status']}"
    )

    print(
        f"Score  : {review['score']}"
    )

    print("\nComments:")

    for comment in review["comments"]:

        print(
            f"- {comment}"
        )

    print("\n")
    print("=" * 60)
    print("WORKFLOW COMPLETED")
    print("=" * 60)


if __name__ == "__main__":

    main()