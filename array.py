import sys

def calculate_score_details(scores):
    """Calculate sum, average, maximum, and minimum of scores."""
    total = sum(scores)
    average = total / len(scores)
    maximum = max(scores)
    minimum = min(scores)
    return total, average, maximum, minimum

if __name__ == "__main__":
    print("=== Score Calculator (ABC Branch) ===")

    try:
        if len(sys.argv) > 1:
            # Case 1: Arguments passed (for Jenkins or CLI)
            scores = list(map(float, sys.argv[1:]))
        else:
            # Case 2: No arguments passed (console mode)
            raw_scores = input("Enter scores separated by space: ")
            scores = list(map(float, raw_scores.split()))

        print("\n=== Program Parameters ===")
        print("Scores:", scores)

        total, avg, maximum, minimum = calculate_score_details(scores)

        print(f"\nSum of Scores = {total:.2f}")
        print(f"Average = {avg:.2f}")
        print(f"Maximum Score = {maximum:.2f}")
        print(f"Minimum Score = {minimum:.2f}")

    except ValueError:
        print("Invalid input! Please enter numeric values only.")
