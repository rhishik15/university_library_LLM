import sympy as sp

def solve_math_expression(expr, operation="auto"):
    try:
        sympy_expr = sp.sympify(expr)
        result = None

        if operation == "auto":
            # Try to guess the operation based on the expression
            if "diff" in expr or "d/d" in expr:
                result = sp.diff(sympy_expr)
                return f"d/dx {expr} = {result}"
            elif "integrate" in expr or "∫" in expr:
                result = sp.integrate(sympy_expr)
                return f"∫{expr} dx = {result}"
            elif "=" in expr:
                # Try to solve equation
                eq = sp.Eq(*map(sp.sympify, expr.split("=")))
                sol = sp.solve(eq)
                return f"Solution to {expr}: {sol}"
            else:
                # Try to evaluate numerically
                result = sympy_expr.evalf()
                return f"{expr} ≈ {result}"
        elif operation == "integrate":
            result = sp.integrate(sympy_expr)
            return f"∫{expr} dx = {result}"
        elif operation == "differentiate":
            result = sp.diff(sympy_expr)
            return f"d/dx {expr} = {result}"
        elif operation == "solve":
            # For equations, expects expr like "x**2 - 4 = 0"
            eq = sp.Eq(*map(sp.sympify, expr.split("=")))
            sol = sp.solve(eq)
            return f"Solution to {expr}: {sol}"
        elif operation == "trig":
            result = sp.trigsimp(sympy_expr)
            return f"Simplified trigonometric expression: {result}"
        elif operation == "calculus":
            # Returns derivative and integral
            derivative = sp.diff(sympy_expr)
            integral = sp.integrate(sympy_expr)
            return f"d/dx {expr} = {derivative}\n∫{expr} dx = {integral}"
        elif operation == "diff_eq":
            # Expects expr like "Eq(f(x).diff(x) - f(x), 0)"
            # User must provide a sympy Eq object as a string
            eq = sp.sympify(expr)
            sol = sp.dsolve(eq)
            return f"Differential equation solution: {sol}"
        elif operation == "basic":
            result = sympy_expr.evalf()
            return f"{expr} ≈ {result}"
        else:
            return "Unknown operation."
    except Exception as e:
        return f"Error solving expression: {e}"

# Example usage:
if __name__ == "__main__":
    print(solve_math_expression("x*ln(x)", "integrate"))
    print(solve_math_expression("sin(x)**2 + cos(x)**2", "trig"))
    print(solve_math_expression("x**2 - 4 = 0", "solve"))
    print(solve_math_expression("x**2", "differentiate"))
    print(solve_math_expression("x**2", "calculus"))
    print(solve_math_expression("Eq(f(x).diff(x) - f(x), 0)", "diff_eq"))
    print(solve_math_expression("2+2", "basic"))