class EquationSolver:
    def __init__(self):
        self.history = []

    def calculate(self, expression: str):
        try:
            result = eval(expression, {"__builtins__": None}, {})           
            self.history.append(f"{expression} = {result}")
            return result

        except ZeroDivisionError:
            return "Error: Cannot divide by zero."
        except Exception:
            return "Error: Invalid mathematical expression."

    def show_history(self):
        print("\n--- Calculation History ---")
        if not self.history:
            print("No calculations made yet.")
        for item in self.history:
            print(item)


if __name__ == "__main__":
    solver = EquationSolver()
    print("Result 1:", solver.calculate("(5 + 5) * 2"))
    print("Result 2:", solver.calculate("100 / 4"))
    print("Result 3:", solver.calculate("10 / 0"))  
    solver.show_history()
