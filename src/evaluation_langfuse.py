
import sys
from pathlib import Path

from dotenv import load_dotenv

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))
sys.path.insert(0, str(PROJECT_DIR / "src"))

load_dotenv()

from langfuse import get_client

from evaluation import evaluate_single_question
from tests.evaluation_dataset import EVALUATION_DATASET


def run_evaluation_with_langfuse():

    langfuse = get_client()

    if not langfuse.auth_check():
        print("Langfuse authentication failed.")
        return

    print("\nStarting Langfuse evaluation...\n")

    results = []

    for test_case in EVALUATION_DATASET:

        print(f"\nEvaluating test case {test_case['id']}")

        # Create one Langfuse trace for each evaluation case
        with langfuse.start_as_current_observation(
            name="text-to-sql-evaluation"
        ) as span:

            result = evaluate_single_question(test_case)

            results.append(result)

            # Attach evaluation details to the observation
            span.update(
                input={
                    "test_id": test_case["id"],
                    "question": test_case["question"]
                },
                output={
                    "sql_valid": result["sql_valid"],
                    "execution_success": result["execution_success"],
                    "result_match": result["result_match"],
                    "status": result["status"]
                }
            )

            # Record numeric evaluation scores
            langfuse.score_current_span(
                name="sql_validity",
                value=float(result["sql_valid"]),
                data_type="NUMERIC"
            )

            langfuse.score_current_span(
                name="execution_success",
                value=float(result["execution_success"]),
                data_type="NUMERIC"
            )

            langfuse.score_current_span(
                name="result_accuracy",
                value=float(result["result_match"]),
                data_type="NUMERIC"
            )

    total = len(results)

    if total:
        print("\n" + "=" * 50)
        print("LANGFUSE EVALUATION SUMMARY")
        print("=" * 50)

        for metric in [
            "sql_valid",
            "execution_success",
            "result_match"
        ]:

            passed = sum(result[metric] for result in results)
            score = passed / total * 100

            print(f"{metric}: {score:.2f}%")

    langfuse.flush()
    langfuse.shutdown()

    print("\nEvaluation scores sent to Langfuse.")


if __name__ == "__main__":

    run_evaluation_with_langfuse()
