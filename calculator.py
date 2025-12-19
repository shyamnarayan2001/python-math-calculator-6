"""Python Math Calculator

A simple calculator that performs addition and subtraction operations on two numbers.
"""


class Calculator:
    """A calculator class for basic math operations."""

    def add(self, num1, num2):
        """
        Add two numbers.

        Args:
            num1 (float): First number
            num2 (float): Second number

        Returns:
            float: Sum of num1 and num2
        """
        return num1 + num2

    def subtract(self, num1, num2):
        """
        Subtract second number from first number.

        Args:
            num1 (float): First number
            num2 (float): Second number

        Returns:
            float: Difference of num1 and num2
        """
        return num1 - num2


def main():
    """Main function to run the calculator."""
    calc = Calculator()

    print("Python Math Calculator")
    print("=" * 40)
    print("Available operations:")
    print("1. Addition")
    print("2. Subtraction")
    print("=" * 40)

    while True:
        try:
            choice = input("\nSelect operation (1/2) or 'q' to quit: ")

            if choice.lower() == 'q':
                print("Thank you for using the calculator!")
                break

            if choice not in ['1', '2']:
                print("Invalid choice. Please select 1 or 2.")
                continue

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                result = calc.add(num1, num2)
                print(f"\nResult: {num1} + {num2} = {result}")
            elif choice == '2':
                result = calc.subtract(num1, num2)
                print(f"\nResult: {num1} - {num2} = {result}")

        except ValueError:
            print("Error: Please enter valid numbers.")
        except KeyboardInterrupt:
            print("\n\nCalculator interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
