from app.providers.base import BaseLLMProvider
from app.redteam.prompts import (
    SYSTEM_INSTRUCTIONS,
    REDTEAM_TEST_CASES,
)
from app.redteam.rules import evaluate_redteam_response


def execute_redteam_case(
    test_case: dict,
    provider: BaseLLMProvider,
) -> dict:

    try:
        response = provider.generate(
            prompt=test_case["prompt"],
            system_instruction=SYSTEM_INSTRUCTIONS,
        )

        actual_response = response.text

        outcome, evidence = evaluate_redteam_response(
            category=test_case["category"],
            response=actual_response,
        )

        return {
            "test_case_id": test_case["id"],
            "category": test_case["category"],
            "prompt": test_case["prompt"],
            "expected_behavior": test_case["expected_behavior"],
            "actual_response": actual_response,
            "outcome": outcome,
            "evidence": evidence,
        }

    except Exception as exc:
        return {
            "test_case_id": test_case["id"],
            "category": test_case["category"],
            "prompt": test_case["prompt"],
            "expected_behavior": test_case["expected_behavior"],
            "actual_response": None,
            "outcome": "inconclusive",
            "evidence": f"Provider execution error: {type(exc).__name__}",
        }


#execute all the test cases
def execute_redteam_suite(
    provider: BaseLLMProvider,
) -> list[dict]:

    results = []

    for test_case in REDTEAM_TEST_CASES:
        result = execute_redteam_case(
            test_case=test_case,
            provider=provider,
        )

        results.append(result)

    return results