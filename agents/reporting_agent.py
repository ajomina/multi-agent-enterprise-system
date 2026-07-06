def reporting_agent(state):

    analysis = state["analysis"]

    report = f"""
====================================
ENTERPRISE REPORT
====================================

EXECUTIVE SUMMARY

{analysis}

BUSINESS RECOMMENDATIONS

1. Increase investment in promising sectors

2. Track KPIs regularly

3. Review performance quarterly

4. Improve decision-making using analytics

====================================
END OF REPORT
====================================
"""

    return {

        "report": report

    }