import sys

def calculate_sum_and_average(scores):
    """Calculate sum and average of scores."""
    total = sum(scores)
    average = total / len(scores)
    return total, average

if __name__ == "__main__":
    print("=== Score Calculator ===")

    try:
        if len(sys.argv) > 1:
            # Case 1: Arguments passed (for Jenkins or CLI)
            scores = list(map(float, sys.argv[1:]))
        else:
            # Case 2: No arguments passed (for console use)
            raw_scores = input("Enter scores separated by space: ")
            scores = list(map(float, raw_scores.split()))

        print("\n=== Program Parameters ===")
        print("Scores:", scores)

        total, avg = calculate_sum_and_average(scores)

        print(f"\nSum of Scores = {total:.2f}")
        print(f"Average = {avg:.2f}")

    except ValueError:
        print("Invalid input! Please enter numeric values only.")
