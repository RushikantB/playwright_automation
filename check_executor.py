from utils.test_executor import TestExecutor

executor = TestExecutor()

print("\n--- Regression Tests ---")
print(executor.get_regression_tests())

print("\n--- Smoke Tests ---")
print(executor.get_smoke_tests())

print("\n--- Individual Tests ---")
print(executor.get_individual_tests())
