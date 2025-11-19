"""
Zero of Functions (ZOF) Solver - CLI Application
Implements 6 numerical methods for finding roots of nonlinear equations
"""

import numpy as np
import sympy as sp
from typing import Callable, Tuple, List, Dict
import sys


class ZOFSolver:
    """Main class for Zero of Functions numerical methods"""
    
    def __init__(self):
        self.x = sp.Symbol('x')
        self.iteration_data = []
    
    def parse_function(self, func_str: str) -> Callable:
        """Parse string function to callable"""
        try:
            expr = sp.sympify(func_str)
            func = sp.lambdify(self.x, expr, 'numpy')
            return func, expr
        except Exception as e:
            raise ValueError(f"Invalid function: {e}")
    
    def bisection_method(self, func_str: str, a: float, b: float, 
                        tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """
        Bisection Method
        Requires: f(a) and f(b) have opposite signs
        """
        func, expr = self.parse_function(func_str)
        self.iteration_data = []
        
        fa = func(a)
        fb = func(b)
        
        if fa * fb > 0:
            return {"error": "f(a) and f(b) must have opposite signs"}
        
        for i in range(1, max_iter + 1):
            c = (a + b) / 2
            fc = func(c)
            error = abs(b - a) / 2
            
            self.iteration_data.append({
                'iteration': i,
                'a': a,
                'b': b,
                'c': c,
                'f(c)': fc,
                'error': error
            })
            
            if error < tol or abs(fc) < tol:
                return {
                    'root': c,
                    'iterations': i,
                    'error': error,
                    'f(root)': fc,
                    'iteration_data': self.iteration_data
                }
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
        
        return {
            'root': c,
            'iterations': max_iter,
            'error': error,
            'f(root)': fc,
            'iteration_data': self.iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def regula_falsi_method(self, func_str: str, a: float, b: float,
                           tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """
        Regula Falsi (False Position) Method
        """
        func, expr = self.parse_function(func_str)
        self.iteration_data = []
        
        fa = func(a)
        fb = func(b)
        
        if fa * fb > 0:
            return {"error": "f(a) and f(b) must have opposite signs"}
        
        c_old = a
        
        for i in range(1, max_iter + 1):
            # False position formula
            c = (a * fb - b * fa) / (fb - fa)
            fc = func(c)
            error = abs(c - c_old) if i > 1 else abs(b - a)
            
            self.iteration_data.append({
                'iteration': i,
                'a': a,
                'b': b,
                'c': c,
                'f(c)': fc,
                'error': error
            })
            
            if error < tol or abs(fc) < tol:
                return {
                    'root': c,
                    'iterations': i,
                    'error': error,
                    'f(root)': fc,
                    'iteration_data': self.iteration_data
                }
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
            
            c_old = c
        
        return {
            'root': c,
            'iterations': max_iter,
            'error': error,
            'f(root)': fc,
            'iteration_data': self.iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def secant_method(self, func_str: str, x0: float, x1: float,
                     tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """
        Secant Method
        """
        func, expr = self.parse_function(func_str)
        self.iteration_data = []
        
        f0 = func(x0)
        f1 = func(x1)
        
        for i in range(1, max_iter + 1):
            if abs(f1 - f0) < 1e-12:
                return {"error": "Division by zero: f(x1) - f(x0) too small"}
            
            # Secant formula
            x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
            f2 = func(x2)
            error = abs(x2 - x1)
            
            self.iteration_data.append({
                'iteration': i,
                'x0': x0,
                'x1': x1,
                'x2': x2,
                'f(x2)': f2,
                'error': error
            })
            
            if error < tol or abs(f2) < tol:
                return {
                    'root': x2,
                    'iterations': i,
                    'error': error,
                    'f(root)': f2,
                    'iteration_data': self.iteration_data
                }
            
            x0, f0 = x1, f1
            x1, f1 = x2, f2
        
        return {
            'root': x2,
            'iterations': max_iter,
            'error': error,
            'f(root)': f2,
            'iteration_data': self.iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def newton_raphson_method(self, func_str: str, x0: float,
                             tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """
        Newton-Raphson Method
        """
        func, expr = self.parse_function(func_str)
        self.iteration_data = []
        
        # Compute derivative
        derivative = sp.diff(expr, self.x)
        df = sp.lambdify(self.x, derivative, 'numpy')
        
        x = x0
        
        for i in range(1, max_iter + 1):
            fx = func(x)
            dfx = df(x)
            
            if abs(dfx) < 1e-12:
                return {"error": "Derivative too small, division by zero"}
            
            # Newton-Raphson formula
            x_new = x - fx / dfx
            error = abs(x_new - x)
            
            self.iteration_data.append({
                'iteration': i,
                'x': x,
                'f(x)': fx,
                "f'(x)": dfx,
                'x_new': x_new,
                'error': error
            })
            
            if error < tol or abs(fx) < tol:
                return {
                    'root': x_new,
                    'iterations': i,
                    'error': error,
                    'f(root)': func(x_new),
                    'iteration_data': self.iteration_data
                }
            
            x = x_new
        
        return {
            'root': x,
            'iterations': max_iter,
            'error': error,
            'f(root)': func(x),
            'iteration_data': self.iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def fixed_point_iteration(self, func_str: str, x0: float,
                             tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """
        Fixed Point Iteration Method
        Solves x = g(x) where g(x) is the rearranged form
        For f(x) = 0, we can write x = x + f(x) or other forms
        """
        # The function should be in the form x = g(x)
        # For example, if f(x) = x^2 - 2, we can use g(x) = sqrt(2)
        g_func, g_expr = self.parse_function(func_str)
        self.iteration_data = []
        
        x = x0
        
        for i in range(1, max_iter + 1):
            x_new = g_func(x)
            error = abs(x_new - x)
            
            self.iteration_data.append({
                'iteration': i,
                'x': x,
                'g(x)': x_new,
                'error': error
            })
            
            if error < tol:
                return {
                    'root': x_new,
                    'iterations': i,
                    'error': error,
                    'iteration_data': self.iteration_data
                }
            
            if abs(x_new) > 1e10:
                return {"error": "Method diverging"}
            
            x = x_new
        
        return {
            'root': x,
            'iterations': max_iter,
            'error': error,
            'iteration_data': self.iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def modified_secant_method(self, func_str: str, x0: float, delta: float = 0.01,
                               tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """
        Modified Secant Method
        Uses a small perturbation delta instead of two initial points
        """
        func, expr = self.parse_function(func_str)
        self.iteration_data = []
        
        x = x0
        
        for i in range(1, max_iter + 1):
            fx = func(x)
            fx_delta = func(x + delta * x)
            
            denominator = fx_delta - fx
            
            if abs(denominator) < 1e-12:
                return {"error": "Division by zero in modified secant"}
            
            # Modified secant formula
            x_new = x - fx * (delta * x) / denominator
            error = abs(x_new - x)
            
            self.iteration_data.append({
                'iteration': i,
                'x': x,
                'f(x)': fx,
                'f(x+δx)': fx_delta,
                'x_new': x_new,
                'error': error
            })
            
            if error < tol or abs(fx) < tol:
                return {
                    'root': x_new,
                    'iterations': i,
                    'error': error,
                    'f(root)': func(x_new),
                    'iteration_data': self.iteration_data
                }
            
            x = x_new
        
        return {
            'root': x,
            'iterations': max_iter,
            'error': error,
            'f(root)': func(x),
            'iteration_data': self.iteration_data,
            'warning': 'Maximum iterations reached'
        }


def print_results(result: Dict, method_name: str):
    """Pretty print results"""
    print("\n" + "="*70)
    print(f"{method_name.upper()}")
    print("="*70)
    
    if 'error' in result:
        print(f"ERROR: {result['error']}")
        return
    
    # Print iteration table
    print("\nIteration Details:")
    print("-"*70)
    
    if result['iteration_data']:
        # Get headers from first iteration
        headers = list(result['iteration_data'][0].keys())
        
        # Print headers
        header_str = " | ".join([f"{h:>12}" for h in headers])
        print(header_str)
        print("-"*70)
        
        # Print rows
        for row in result['iteration_data']:
            row_str = " | ".join([f"{row[h]:>12.6e}" if isinstance(row[h], float) 
                                  else f"{row[h]:>12}" for h in headers])
            print(row_str)
    
    print("-"*70)
    print(f"\nFinal Results:")
    print(f"  Root: {result['root']:.10f}")
    print(f"  f(root): {result.get('f(root)', 'N/A'):.10e}" if isinstance(result.get('f(root)'), float) else f"  f(root): {result.get('f(root)', 'N/A')}")
    print(f"  Error: {result['error']:.10e}")
    print(f"  Iterations: {result['iterations']}")
    
    if 'warning' in result:
        print(f"\n  WARNING: {result['warning']}")
    
    print("="*70 + "\n")


def main_menu():
    """Main CLI menu"""
    solver = ZOFSolver()
    
    while True:
        print("\n" + "="*70)
        print("ZERO OF FUNCTIONS (ZOF) SOLVER - CLI")
        print("="*70)
        print("\nSelect a numerical method:")
        print("  1. Bisection Method")
        print("  2. Regula Falsi (False Position) Method")
        print("  3. Secant Method")
        print("  4. Newton-Raphson Method")
        print("  5. Fixed Point Iteration Method")
        print("  6. Modified Secant Method")
        print("  0. Exit")
        print("-"*70)
        
        try:
            choice = input("\nEnter your choice (0-6): ").strip()
            
            if choice == '0':
                print("\nThank you for using ZOF Solver!")
                sys.exit(0)
            
            if choice not in ['1', '2', '3', '4', '5', '6']:
                print("Invalid choice! Please select 0-6.")
                continue
            
            # Get common inputs
            print("\nEnter function f(x) = 0")
            print("Examples: x**3 - x - 2, cos(x) - x, exp(x) - 3*x")
            func_str = input("f(x) = ").strip()
            
            max_iter = int(input("Maximum iterations [100]: ").strip() or "100")
            tol = float(input("Tolerance [1e-6]: ").strip() or "1e-6")
            
            result = None
            
            if choice == '1':
                # Bisection
                a = float(input("Enter lower bound a: ").strip())
                b = float(input("Enter upper bound b: ").strip())
                result = solver.bisection_method(func_str, a, b, tol, max_iter)
                print_results(result, "Bisection Method")
            
            elif choice == '2':
                # Regula Falsi
                a = float(input("Enter lower bound a: ").strip())
                b = float(input("Enter upper bound b: ").strip())
                result = solver.regula_falsi_method(func_str, a, b, tol, max_iter)
                print_results(result, "Regula Falsi Method")
            
            elif choice == '3':
                # Secant
                x0 = float(input("Enter first initial guess x0: ").strip())
                x1 = float(input("Enter second initial guess x1: ").strip())
                result = solver.secant_method(func_str, x0, x1, tol, max_iter)
                print_results(result, "Secant Method")
            
            elif choice == '4':
                # Newton-Raphson
                x0 = float(input("Enter initial guess x0: ").strip())
                result = solver.newton_raphson_method(func_str, x0, tol, max_iter)
                print_results(result, "Newton-Raphson Method")
            
            elif choice == '5':
                # Fixed Point - need g(x) form
                print("\nNote: For Fixed Point, enter g(x) where x = g(x)")
                print("Example: For f(x) = x^2 - 2, use g(x) = sqrt(2) or (2/x + x)/2")
                g_str = input("g(x) = ").strip()
                x0 = float(input("Enter initial guess x0: ").strip())
                result = solver.fixed_point_iteration(g_str, x0, tol, max_iter)
                print_results(result, "Fixed Point Iteration Method")
            
            elif choice == '6':
                # Modified Secant
                x0 = float(input("Enter initial guess x0: ").strip())
                delta = float(input("Enter perturbation delta [0.01]: ").strip() or "0.01")
                result = solver.modified_secant_method(func_str, x0, delta, tol, max_iter)
                print_results(result, "Modified Secant Method")
            
            input("\nPress Enter to continue...")
        
        except KeyboardInterrupt:
            print("\n\nInterrupted by user. Exiting...")
            sys.exit(0)
        except Exception as e:
            print(f"\nError: {e}")
            input("Press Enter to continue...")


if __name__ == "__main__":
    print("\nWelcome to Zero of Functions (ZOF) Solver!")
    main_menu()

