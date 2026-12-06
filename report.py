def print_report(summary):

    print("FINAL TEST REPORT")
    print("=================")

    print("Total:", summary["total"])
    print("Passed:", summary["passed"])
    print("Failed:", summary["failed"])
    print("Blocked:", summary["blocked"])