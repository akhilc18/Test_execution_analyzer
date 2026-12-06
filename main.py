def analyze_results(results):

    total = len(results)

    passed = results.count("PASS")
    failed = results.count("FAIL")
    blocked = results.count("BLOCKED")

    if total == 0:
        return {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "blocked": 0,
            "pass_percentage": 0
        }

    percentage = (passed / total) * 100

    return {
        "total": total,
        "passed": passed,
        "failed": failed,
        "blocked": blocked,
        "pass_percentage": percentage
    }
def get_failure_rate(results):

    total = len(results)

    if total == 0:
        return 0

    failed = results.count("FAIL")

    return (failed / total) * 100

if __name__ == "__main__":

    results = [
        "PASS",
        "PASS",
        "FAIL",
        "PASS",
        "BLOCKED",
        "FAIL"
    ]

    summary = analyze_results(results)

    print("TEST EXECUTION SUMMARY")
    print("----------------------")

    for key, value in summary.items():
        print(f"{key}: {value}")

    print("Failure percentage:",
      get_failure_rate(results))