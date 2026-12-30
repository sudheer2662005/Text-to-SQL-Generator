
import sys
from pathlib import Path

# Add project root and src folder to Python path
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))
sys.path.insert(0, str(PROJECT_DIR / "src"))

from main_pipeline import run_pipeline
from sql_validator import validate_sql
from sql_executor import execute_sql

from tests.evaluation_dataset import EVALUATION_DATASET


def normalize_rows(rows):
    """
    Sort query results so that different row ordering
    does not affect evaluation.
    """

    normalized = [tuple(row) for row in rows]

    return sorted(normalized, key=repr)


def evaluate_single_question(test_case):

    question = test_case["question"]
    expected_sql = test_case["expected_sql"]

    print("\n" + "=" * 60)
    print("TEST CASE:", test_case["id"])
    print("QUESTION:", question)

    # Step 1: Generate SQL using the actual pipeline
    try:
        response = run_pipeline(question)

        if isinstance(response, str):
            return {
                "id": test_case["id"],
                "question": question,
                "sql_valid": False,
                "execution_success": False,
                "result_match": False,
                "status": "Pipeline rejected question"
            }

        generated_sql = response.generated_sql

    except Exception as error:

        return {
            "id": test_case["id"],
            "question": question,
            "sql_valid": False,
            "execution_success": False,
            "result_match": False,
            "status": f"Generation error: {type(error).__name__}"
        }

    print("GENERATED SQL:", generated_sql)

    # Step 2: Validate generated SQL
    is_valid, validation_message = validate_sql(generated_sql)

    if not is_valid:

        return {
            "id": test_case["id"],
            "question": question,
            "sql_valid": False,
            "execution_success": False,
            "result_match": False,
            "status": validation_message
        }

    # Step 3: Execute generated SQL
    generated_columns, generated_rows = execute_sql(generated_sql)

    if isinstance(generated_rows, str):

        return {
            "id": test_case["id"],
            "question": question,
            "sql_valid": True,
            "execution_success": False,
            "result_match": False,
            "status": "Generated SQL execution failed"
        }

    # Step 4: Execute expected SQL
    expected_columns, expected_rows = execute_sql(expected_sql)

    if isinstance(expected_rows, str):

        return {
            "id": test_case["id"],
            "question": question,
            "sql_valid": True,
            "execution_success": True,
            "result_match": False,
            "status": "Expected SQL execution failed"
        }

    # Step 5: Compare actual and expected results
    generated_results = normalize_rows(generated_rows)
    expected_results = normalize_rows(expected_rows)

    result_match = generated_results == expected_results

    print("SQL VALID:", is_valid)
    print("EXECUTION SUCCESS:", True)
    print("RESULT MATCH:", result_match)

    return {
        "id": test_case["id"],
        "question": question,
        "sql_valid": True,
        "execution_success": True,
        "result_match": result_match,
        "status": "Passed" if result_match else "Result mismatch"
    }


def evaluate_dataset(dataset):

    evaluation_results = []

    for test_case in dataset:

        result = evaluate_single_question(test_case)

        evaluation_results.append(result)

    total = len(evaluation_results)

    if total == 0:
        print("No evaluation test cases found.")
        return []

    valid_count = sum(
        result["sql_valid"]
        for result in evaluation_results
    )

    execution_count = sum(
        result["execution_success"]
        for result in evaluation_results
    )

    match_count = sum(
        result["result_match"]
        for result in evaluation_results
    )

    print("\n" + "=" * 60)
    print("FINAL EVALUATION REPORT")
    print("=" * 60)

    print(f"Total test cases: {total}")
    print(f"SQL validity: {valid_count}/{total} ({valid_count / total * 100:.2f}%)")
    print(f"Execution success: {execution_count}/{total} ({execution_count / total * 100:.2f}%)")
    print(f"Result accuracy: {match_count}/{total} ({match_count / total * 100:.2f}%)")

    print("\nINDIVIDUAL RESULTS")

    for result in evaluation_results:

        print(
            f"Test {result['id']}: "
            f"{result['status']}"
        )

    return evaluation_results


if __name__ == "__main__":

    # Start with one test to avoid unnecessary Gemini API requests.
    evaluate_dataset(EVALUATION_DATASET)
