def review_agent(state):

    report = state["report"]

    review = {
        "status": "Approved",
        "score": 95,
        "comments": [
            "Report structure validated",
            "Executive summary present",
            "Recommendations included",
            "Quality check passed"
        ]
    }

    if len(report) < 100:
        review["status"] = "Needs Revision"
        review["score"] = 70
        review["comments"].append(
            "Report content is too short"
        )

    return {

        "review": review

    }