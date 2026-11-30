
import unittest
import os
import sys
import io
import shutil
import json
from datetime import datetime
from contextlib import redirect_stdout, redirect_stderr

# Project paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(BASE_DIR, "TDD_Results")

SOURCE_FILES = [
    "email_validator.py",
    "test_email_validator.py"
]


def save_stage(stage_name):
    stage_dir = os.path.join(RESULTS_DIR, stage_name)
    os.makedirs(stage_dir, exist_ok=True)

    # Save source code snapshots
    source_dir = os.path.join(stage_dir, "Source_Code")
    os.makedirs(source_dir, exist_ok=True)

    for filename in SOURCE_FILES:
        source_path = os.path.join(BASE_DIR, filename)

        if os.path.exists(source_path):
            shutil.copy2(
                source_path,
                os.path.join(source_dir, filename)
            )

    # Run all unit tests and capture output
    output = io.StringIO()

    loader = unittest.TestLoader()
    suite = loader.discover(BASE_DIR, pattern="test_*.py")

    runner = unittest.TextTestRunner(
        stream=output,
        verbosity=2
    )

    start_time = datetime.now()

    with redirect_stdout(sys.stdout), redirect_stderr(sys.stderr):
        result = runner.run(suite)

    end_time = datetime.now()

    test_output = output.getvalue()

    # Save test results
    report_path = os.path.join(stage_dir, "test_results.txt")

    with open(report_path, "w", encoding="utf-8") as file:
        file.write("TDD Stage: " + stage_name + "\n")
        file.write("Start Time: " + start_time.isoformat() + "\n")
        file.write("End Time: " + end_time.isoformat() + "\n")
        file.write("Total Tests: " + str(result.testsRun) + "\n")
        file.write("Successful Tests: " +
                   str(result.testsRun - len(result.failures) -
                       len(result.errors)) + "\n")
        file.write("Failed Tests: " + str(len(result.failures)) + "\n")
        file.write("Errors: " + str(len(result.errors)) + "\n")
        file.write("\nDetailed Test Output:\n")
        file.write(test_output)

    # Save structured summary
    summary = {
        "stage": stage_name,
        "start_time": start_time.isoformat(),
        "end_time": end_time.isoformat(),
        "total_tests": result.testsRun,
        "successful_tests": (
            result.testsRun - len(result.failures) - len(result.errors)
        ),
        "failed_tests": len(result.failures),
        "errors": len(result.errors),
        "status": "PASS" if result.wasSuccessful() else "FAIL"
    }

    with open(
        os.path.join(stage_dir, "summary.json"),
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(summary, file, indent=4)

    print("\nStage:", stage_name)
    print("Tests:", result.testsRun)
    print("Failures:", len(result.failures))
    print("Errors:", len(result.errors))
    print("Status:", summary["status"])
    print("Results saved in:", stage_dir)

    return result.wasSuccessful()


if __name__ == "__main__":
    print("Mentcare TDD Automatic Test Recorder")
    print("------------------------------------")

    print("\nAvailable stages:")
    print("1. Red")
    print("2. Green")
    print("3. Refactor")

    choice = input("\nSelect stage (1-3): ").strip()

    stages = {
        "1": "Red",
        "2": "Green",
        "3": "Refactor"
    }

    if choice not in stages:
        print("Invalid choice.")
        sys.exit(1)

    save_stage(stages[choice])
