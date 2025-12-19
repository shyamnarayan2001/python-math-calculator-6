# Python Math Calculator

## Description
A simple Python calculator that performs basic math operations (addition and subtraction) on two numbers.

## Features
- ✅ Addition of two numbers
- ✅ Subtraction of two numbers
- ✅ User-friendly command-line interface
- ✅ Error handling for invalid inputs
- ✅ Object-oriented design

## Project Structure
```
python-math-calculator-6/
├── calculator.py          # Main calculator implementation
├── tests/
│   └── test_calculator.py # Unit tests
├── README.md             # Project documentation
├── requirements.txt      # Python dependencies
└── .gitignore           # Git ignore file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/shyamnarayan2001/python-math-calculator-6.git
cd python-math-calculator-6
```

2. (Optional) Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies (if any):
```bash
pip install -r requirements.txt
```

## Usage

Run the calculator:
```bash
python calculator.py
```

### Example Session
```
Python Math Calculator
========================================
Available operations:
1. Addition
2. Subtraction
========================================

Select operation (1/2) or 'q' to quit: 1
Enter first number: 10
Enter second number: 5

Result: 10.0 + 5.0 = 15.0

Select operation (1/2) or 'q' to quit: 2
Enter first number: 20
Enter second number: 8

Result: 20.0 - 8.0 = 12.0
```

## Running Tests

Run the unit tests:
```bash
python -m pytest tests/
```

Or run tests with coverage:
```bash
python -m pytest tests/ --cov=calculator
```

## API Documentation

### Calculator Class

#### `add(num1, num2)`
Adds two numbers together.

**Parameters:**
- `num1` (float): First number
- `num2` (float): Second number

**Returns:**
- float: Sum of num1 and num2

**Example:**
```python
calc = Calculator()
result = calc.add(5, 3)  # Returns 8
```

#### `subtract(num1, num2)`
Subtracts the second number from the first number.

**Parameters:**
- `num1` (float): First number
- `num2` (float): Second number

**Returns:**
- float: Difference of num1 and num2

**Example:**
```python
calc = Calculator()
result = calc.subtract(10, 4)  # Returns 6
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Author

Developed by Narayan

## Version

Current version: 1.0.0
