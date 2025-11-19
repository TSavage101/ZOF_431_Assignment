"""
Flask Web Application for Zero of Functions (ZOF) Solver
"""

from flask import Flask, render_template, request, jsonify
import numpy as np
import sympy as sp
from typing import Dict
import traceback

app = Flask(__name__)


class ZOFWebSolver:
    """Web version of ZOF Solver"""
    
    def __init__(self):
        self.x = sp.Symbol('x')
    
    def parse_function(self, func_str: str):
        """Parse string function to callable"""
        try:
            expr = sp.sympify(func_str)
            func = sp.lambdify(self.x, expr, 'numpy')
            return func, expr
        except Exception as e:
            raise ValueError(f"Invalid function: {str(e)}")
    
    def bisection_method(self, func_str: str, a: float, b: float, 
                        tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """Bisection Method"""
        func, expr = self.parse_function(func_str)
        iteration_data = []
        
        fa = float(func(a))
        fb = float(func(b))
        
        if fa * fb > 0:
            return {"error": "f(a) and f(b) must have opposite signs"}
        
        c = a
        error = abs(b - a)
        
        for i in range(1, max_iter + 1):
            c = (a + b) / 2
            fc = float(func(c))
            error = abs(b - a) / 2
            
            iteration_data.append({
                'iteration': i,
                'a': round(a, 8),
                'b': round(b, 8),
                'c': round(c, 8),
                'f(c)': round(fc, 10),
                'error': round(error, 10)
            })
            
            if error < tol or abs(fc) < tol:
                return {
                    'success': True,
                    'root': round(c, 10),
                    'iterations': i,
                    'error': round(error, 10),
                    'f_root': round(fc, 10),
                    'iteration_data': iteration_data
                }
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
        
        return {
            'success': True,
            'root': round(c, 10),
            'iterations': max_iter,
            'error': round(error, 10),
            'f_root': round(float(func(c)), 10),
            'iteration_data': iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def regula_falsi_method(self, func_str: str, a: float, b: float,
                           tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """Regula Falsi Method"""
        func, expr = self.parse_function(func_str)
        iteration_data = []
        
        fa = float(func(a))
        fb = float(func(b))
        
        if fa * fb > 0:
            return {"error": "f(a) and f(b) must have opposite signs"}
        
        c_old = a
        c = a
        error = abs(b - a)
        
        for i in range(1, max_iter + 1):
            c = (a * fb - b * fa) / (fb - fa)
            fc = float(func(c))
            error = abs(c - c_old) if i > 1 else abs(b - a)
            
            iteration_data.append({
                'iteration': i,
                'a': round(a, 8),
                'b': round(b, 8),
                'c': round(c, 8),
                'f(c)': round(fc, 10),
                'error': round(error, 10)
            })
            
            if error < tol or abs(fc) < tol:
                return {
                    'success': True,
                    'root': round(c, 10),
                    'iterations': i,
                    'error': round(error, 10),
                    'f_root': round(fc, 10),
                    'iteration_data': iteration_data
                }
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
            
            c_old = c
        
        return {
            'success': True,
            'root': round(c, 10),
            'iterations': max_iter,
            'error': round(error, 10),
            'f_root': round(float(func(c)), 10),
            'iteration_data': iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def secant_method(self, func_str: str, x0: float, x1: float,
                     tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """Secant Method"""
        func, expr = self.parse_function(func_str)
        iteration_data = []
        
        f0 = float(func(x0))
        f1 = float(func(x1))
        x2 = x1
        error = abs(x1 - x0)
        
        for i in range(1, max_iter + 1):
            if abs(f1 - f0) < 1e-12:
                return {"error": "Division by zero: f(x1) - f(x0) too small"}
            
            x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
            f2 = float(func(x2))
            error = abs(x2 - x1)
            
            iteration_data.append({
                'iteration': i,
                'x0': round(x0, 8),
                'x1': round(x1, 8),
                'x2': round(x2, 8),
                'f(x2)': round(f2, 10),
                'error': round(error, 10)
            })
            
            if error < tol or abs(f2) < tol:
                return {
                    'success': True,
                    'root': round(x2, 10),
                    'iterations': i,
                    'error': round(error, 10),
                    'f_root': round(f2, 10),
                    'iteration_data': iteration_data
                }
            
            x0, f0 = x1, f1
            x1, f1 = x2, f2
        
        return {
            'success': True,
            'root': round(x2, 10),
            'iterations': max_iter,
            'error': round(error, 10),
            'f_root': round(float(func(x2)), 10),
            'iteration_data': iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def newton_raphson_method(self, func_str: str, x0: float,
                             tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """Newton-Raphson Method"""
        func, expr = self.parse_function(func_str)
        iteration_data = []
        
        derivative = sp.diff(expr, self.x)
        df = sp.lambdify(self.x, derivative, 'numpy')
        
        x = x0
        error = float('inf')
        
        for i in range(1, max_iter + 1):
            fx = float(func(x))
            dfx = float(df(x))
            
            if abs(dfx) < 1e-12:
                return {"error": "Derivative too small, division by zero"}
            
            x_new = x - fx / dfx
            error = abs(x_new - x)
            
            iteration_data.append({
                'iteration': i,
                'x': round(x, 8),
                'f(x)': round(fx, 10),
                "f'(x)": round(dfx, 10),
                'x_new': round(x_new, 8),
                'error': round(error, 10)
            })
            
            if error < tol or abs(fx) < tol:
                return {
                    'success': True,
                    'root': round(x_new, 10),
                    'iterations': i,
                    'error': round(error, 10),
                    'f_root': round(float(func(x_new)), 10),
                    'iteration_data': iteration_data
                }
            
            x = x_new
        
        return {
            'success': True,
            'root': round(x, 10),
            'iterations': max_iter,
            'error': round(error, 10),
            'f_root': round(float(func(x)), 10),
            'iteration_data': iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def fixed_point_iteration(self, func_str: str, x0: float,
                             tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """Fixed Point Iteration Method"""
        g_func, g_expr = self.parse_function(func_str)
        iteration_data = []
        
        x = x0
        error = float('inf')
        
        for i in range(1, max_iter + 1):
            x_new = float(g_func(x))
            error = abs(x_new - x)
            
            iteration_data.append({
                'iteration': i,
                'x': round(x, 8),
                'g(x)': round(x_new, 8),
                'error': round(error, 10)
            })
            
            if error < tol:
                return {
                    'success': True,
                    'root': round(x_new, 10),
                    'iterations': i,
                    'error': round(error, 10),
                    'iteration_data': iteration_data
                }
            
            if abs(x_new) > 1e10:
                return {"error": "Method diverging"}
            
            x = x_new
        
        return {
            'success': True,
            'root': round(x, 10),
            'iterations': max_iter,
            'error': round(error, 10),
            'iteration_data': iteration_data,
            'warning': 'Maximum iterations reached'
        }
    
    def modified_secant_method(self, func_str: str, x0: float, delta: float = 0.01,
                               tol: float = 1e-6, max_iter: int = 100) -> Dict:
        """Modified Secant Method"""
        func, expr = self.parse_function(func_str)
        iteration_data = []
        
        x = x0
        error = float('inf')
        
        for i in range(1, max_iter + 1):
            fx = float(func(x))
            fx_delta = float(func(x + delta * x))
            
            denominator = fx_delta - fx
            
            if abs(denominator) < 1e-12:
                return {"error": "Division by zero in modified secant"}
            
            x_new = x - fx * (delta * x) / denominator
            error = abs(x_new - x)
            
            iteration_data.append({
                'iteration': i,
                'x': round(x, 8),
                'f(x)': round(fx, 10),
                'f(x+δx)': round(fx_delta, 10),
                'x_new': round(x_new, 8),
                'error': round(error, 10)
            })
            
            if error < tol or abs(fx) < tol:
                return {
                    'success': True,
                    'root': round(x_new, 10),
                    'iterations': i,
                    'error': round(error, 10),
                    'f_root': round(float(func(x_new)), 10),
                    'iteration_data': iteration_data
                }
            
            x = x_new
        
        return {
            'success': True,
            'root': round(x, 10),
            'iterations': max_iter,
            'error': round(error, 10),
            'f_root': round(float(func(x)), 10),
            'iteration_data': iteration_data,
            'warning': 'Maximum iterations reached'
        }


solver = ZOFWebSolver()


@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')


@app.route('/solve', methods=['POST'])
def solve():
    """Solve endpoint"""
    try:
        data = request.get_json()
        
        method = data.get('method')
        func_str = data.get('function')
        tol = float(data.get('tolerance', 1e-6))
        max_iter = int(data.get('max_iterations', 100))
        
        result = None
        
        if method == 'bisection':
            a = float(data.get('a'))
            b = float(data.get('b'))
            result = solver.bisection_method(func_str, a, b, tol, max_iter)
        
        elif method == 'regula_falsi':
            a = float(data.get('a'))
            b = float(data.get('b'))
            result = solver.regula_falsi_method(func_str, a, b, tol, max_iter)
        
        elif method == 'secant':
            x0 = float(data.get('x0'))
            x1 = float(data.get('x1'))
            result = solver.secant_method(func_str, x0, x1, tol, max_iter)
        
        elif method == 'newton_raphson':
            x0 = float(data.get('x0'))
            result = solver.newton_raphson_method(func_str, x0, tol, max_iter)
        
        elif method == 'fixed_point':
            x0 = float(data.get('x0'))
            result = solver.fixed_point_iteration(func_str, x0, tol, max_iter)
        
        elif method == 'modified_secant':
            x0 = float(data.get('x0'))
            delta = float(data.get('delta', 0.01))
            result = solver.modified_secant_method(func_str, x0, delta, tol, max_iter)
        
        else:
            return jsonify({'error': 'Invalid method selected'}), 400
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e), 'traceback': traceback.format_exc()}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

