import math
import sys
from typing import Union, List, Tuple

class Calculator:
    """A comprehensive calculator class with basic and advanced operations"""
    
    def __init__(self):
        """Initialize the calculator"""
        self.history: List[str] = []
        self.memory: float = 0
    
    # Basic Operations
    def add(self, x: float, y: float) -> float:
        """Add two numbers"""
        return x + y
    
    def subtract(self, x: float, y: float) -> float:
        """Subtract two numbers"""
        return x - y
    
    def multiply(self, x: float, y: float) -> float:
        """Multiply two numbers"""
        return x * y
    
    def divide(self, x: float, y: float) -> Union[float, str]:
        """Divide two numbers with zero division check"""
        if y == 0:
            return "Error: Cannot divide by zero"
        return x / y
    
    def modulo(self, x: float, y: float) -> Union[float, str]:
        """Get remainder of division"""
        if y == 0:
            return "Error: Cannot divide by zero"
        return x % y
    
    def power(self, x: float, y: float) -> float:
        """Raise x to the power of y"""
        return x ** y
    
    # Advanced Operations
    def square_root(self, x: float) -> Union[float, str]:
        """Calculate square root"""
        if x < 0:
            return "Error: Cannot calculate square root of negative number"
        return math.sqrt(x)
    
    def factorial(self, x: float) -> Union[int, str]:
        """Calculate factorial"""
        if x < 0 or x != int(x):
            return "Error: Factorial only works with non-negative integers"
        return math.factorial(int(x))
    
    def sine(self, x: float) -> float:
        """Calculate sine (x in degrees)"""
        return math.sin(math.radians(x))
    
    def cosine(self, x: float) -> float:
        """Calculate cosine (x in degrees)"""
        return math.cos(math.radians(x))
    
    def tangent(self, x: float) -> float:
        """Calculate tangent (x in degrees)"""
        return math.tan(math.radians(x))
    
    def logarithm(self, x: float, base: float = 10) -> Union[float, str]:
        """Calculate logarithm"""
        if x <= 0:
            return "Error: Logarithm undefined for non-positive numbers"
        if base <= 0 or base == 1:
            return "Error: Invalid base for logarithm"
        return math.log(x, base)
    
    def natural_log(self, x: float) -> Union[float, str]:
        """Calculate natural logarithm (ln)"""
        if x <= 0:
            return "Error: Logarithm undefined for non-positive numbers"
        return math.log(x)
    
    def absolute_value(self, x: float) -> float:
        """Get absolute value"""
        return abs(x)
    
    def percentage(self, x: float, y: float) -> float:
        """Calculate y% of x"""
        return (x * y) / 100
    
    # Memory Functions
    def memory_add(self, value: float) -> None:
        """Add value to memory"""
        self.memory += value
    
    def memory_subtract(self, value: float) -> None:
        """Subtract value from memory"""
        self.memory -= value
    
    def memory_clear(self) -> None:
        """Clear memory"""
        self.memory = 0
    
    def memory_recall(self) -> float:
        """Recall memory value"""
        return self.memory
    
    # History Functions
    def add_to_history(self, operation: str) -> None:
        """Add operation to history"""
        self.history.append(operation)
    
    def show_history(self) -> None:
        """Display calculation history"""
        if not self.history:
            print("\n📋 History is empty")
            return
        
        print("\n" + "=" * 50)
        print("📋 CALCULATION HISTORY")
        print("=" * 50)
        for i, operation in enumerate(self.history, 1):
            print(f"{i}. {operation}")
        print("=" * 50)
    
    def clear_history(self) -> None:
        """Clear calculation history"""
        self.history.clear()
        print("\n✓ History cleared")

class CalculatorUI:
    """User interface for the calculator"""
    
    def __init__(self):
        """Initialize the UI and calculator"""
        self.calc = Calculator()
    
    def display_menu(self) -> None:
        """Display main menu"""
        print("\n" + "=" * 60)
        print("🧮 ADVANCED CALCULATOR APPLICATION".center(60))
        print("=" * 60)
        print("\n📌 BASIC OPERATIONS:")
        print("  1.  Addition (+)")
        print("  2.  Subtraction (-)")
        print("  3.  Multiplication (*)")
        print("  4.  Division (/)")
        print("  5.  Modulo (%)")
        print("  6.  Power (**)")
        print("\n📊 ADVANCED OPERATIONS:")
        print("  7.  Square Root (√)")
        print("  8.  Factorial (!)")
        print("  9.  Sine (sin)")
        print("  10. Cosine (cos)")
        print("  11. Tangent (tan)")
        print("  12. Logarithm (log)")
        print("  13. Natural Logarithm (ln)")
        print("  14. Absolute Value (|x|)")
        print("  15. Percentage (%)")
        print("\n💾 MEMORY OPERATIONS:")
        print("  16. Memory Add (M+)")
        print("  17. Memory Subtract (M-)")
        print("  18. Memory Recall (MR)")
        print("  19. Memory Clear (MC)")
        print("\n📋 UTILITIES:")
        print("  20. View History")
        print("  21. Clear History")
        print("  22. Exit")
        print("=" * 60)
    
    def get_float_input(self, prompt: str) -> Union[float, None]:
        """Get float input from user with error handling"""
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")
            return None
    
    def get_choice(self) -> str:
        """Get user's choice"""
        choice = input("\n👉 Enter your choice (1-22): ").strip()
        return choice
    
    def perform_binary_operation(self, operation_name: str, operation_func) -> None:
        """Perform a binary operation (requires two numbers)"""
        num1 = self.get_float_input("Enter first number: ")
        if num1 is None:
            return
        
        num2 = self.get_float_input("Enter second number: ")
        if num2 is None:
            return
        
        result = operation_func(num1, num2)
        
        if isinstance(result, str):  # Error message
            print(f"\n{result}")
        else:
            print(f"\n✓ Result: {num1} {operation_name} {num2} = {result}")
            self.calc.add_to_history(f"{num1} {operation_name} {num2} = {result}")
    
    def perform_unary_operation(self, operation_name: str, operation_func) -> None:
        """Perform a unary operation (requires one number)"""
        num = self.get_float_input(f"Enter {operation_name} argument: ")
        if num is None:
            return
        
        result = operation_func(num)
        
        if isinstance(result, str):  # Error message
            print(f"\n{result}")
        else:
            print(f"\n✓ Result: {operation_name}({num}) = {result}")
            self.calc.add_to_history(f"{operation_name}({num}) = {result}")
    
    def run(self) -> None:
        """Main calculator loop"""
        print("\n🎉 Welcome to Advanced Calculator!")
        print("This calculator supports basic and advanced mathematical operations.\n")
        
        while True:
            self.display_menu()
            choice = self.get_choice()
            
            try:
                # Basic Operations
                if choice == '1':
                    self.perform_binary_operation("+", self.calc.add)
                
                elif choice == '2':
                    self.perform_binary_operation("-", self.calc.subtract)
                
                elif choice == '3':
                    self.perform_binary_operation("*", self.calc.multiply)
                
                elif choice == '4':
                    self.perform_binary_operation("/", self.calc.divide)
                
                elif choice == '5':
                    self.perform_binary_operation("%", self.calc.modulo)
                
                elif choice == '6':
                    self.perform_binary_operation("**", self.calc.power)
                
                # Advanced Operations
                elif choice == '7':
                    self.perform_unary_operation("√", self.calc.square_root)
                
                elif choice == '8':
                    self.perform_unary_operation("!", self.calc.factorial)
                
                elif choice == '9':
                    self.perform_unary_operation("sin", self.calc.sine)
                
                elif choice == '10':
                    self.perform_unary_operation("cos", self.calc.cosine)
                
                elif choice == '11':
                    self.perform_unary_operation("tan", self.calc.tangent)
                
                elif choice == '12':
                    num = self.get_float_input("Enter number: ")
                    if num is not None:
                        base = self.get_float_input("Enter base (default 10): ")
                        if base is None:
                            base = 10
                        result = self.calc.logarithm(num, base)
                        if isinstance(result, str):
                            print(f"\n{result}")
                        else:
                            print(f"\n✓ Result: log({num}, {base}) = {result}")
                            self.calc.add_to_history(f"log({num}, {base}) = {result}")
                
                elif choice == '13':
                    self.perform_unary_operation("ln", self.calc.natural_log)
                
                elif choice == '14':
                    self.perform_unary_operation("|x|", self.calc.absolute_value)
                
                elif choice == '15':
                    num1 = self.get_float_input("Enter number: ")
                    if num1 is not None:
                        num2 = self.get_float_input("Enter percentage: ")
                        if num2 is not None:
                            result = self.calc.percentage(num1, num2)
                            print(f"\n✓ Result: {num2}% of {num1} = {result}")
                            self.calc.add_to_history(f"{num2}% of {num1} = {result}")
                
                # Memory Operations
                elif choice == '16':
                    value = self.get_float_input("Enter value to add to memory: ")
                    if value is not None:
                        self.calc.memory_add(value)
                        print(f"✓ Memory: {self.calc.memory_recall()}")
                
                elif choice == '17':
                    value = self.get_float_input("Enter value to subtract from memory: ")
                    if value is not None:
                        self.calc.memory_subtract(value)
                        print(f"✓ Memory: {self.calc.memory_recall()}")
                
                elif choice == '18':
                    memory_value = self.calc.memory_recall()
                    print(f"\n✓ Memory Recall: {memory_value}")
                
                elif choice == '19':
                    self.calc.memory_clear()
                    print("✓ Memory cleared")
                
                # Utilities
                elif choice == '20':
                    self.calc.show_history()
                
                elif choice == '21':
                    self.calc.clear_history()
                
                elif choice == '22':
                    print("\n" + "=" * 60)
                    print("👋 Thank you for using Advanced Calculator!")
                    print("Goodbye!".center(60))
                    print("=" * 60 + "\n")
                    sys.exit(0)
                
                else:
                    print("❌ Invalid choice! Please select between 1 and 22.")
            
            except Exception as e:
                print(f"❌ An error occurred: {str(e)}")

def main():
    """Main entry point"""
    ui = CalculatorUI()
    ui.run()

if __name__ == "__main__":
    main()
