"""
Test Examples for ZOF Solver
Run this to verify all methods are working correctly
"""

from ZOF_CLI import ZOFSolver


def test_all_methods():
    """Test all 6 numerical methods with known examples"""
    
    solver = ZOFSolver()
    
    print("\n" + "="*70)
    print("TESTING ALL NUMERICAL METHODS")
    print("="*70 + "\n")
    
    # Test 1: Bisection Method
    print("Test 1: Bisection Method")
    print("Function: x**3 - x - 2, Interval: [1, 2]")
    result = solver.bisection_method("x**3 - x - 2", 1, 2, tol=1e-6, max_iter=100)
    if result.get('root') is not None:
        print(f"✓ Root found: {result['root']:.6f} (Expected: ~1.521)")
        print(f"  Iterations: {result['iterations']}, Error: {result['error']:.2e}")
    else:
        print(f"✗ Failed: {result.get('error', 'Unknown error')}")
    print()
    
    # Test 2: Regula Falsi Method
    print("Test 2: Regula Falsi (False Position) Method")
    print("Function: x**3 - x - 2, Interval: [1, 2]")
    result = solver.regula_falsi_method("x**3 - x - 2", 1, 2, tol=1e-6, max_iter=100)
    if result.get('root') is not None:
        print(f"✓ Root found: {result['root']:.6f} (Expected: ~1.521)")
        print(f"  Iterations: {result['iterations']}, Error: {result['error']:.2e}")
    else:
        print(f"✗ Failed: {result.get('error', 'Unknown error')}")
    print()
    
    # Test 3: Secant Method
    print("Test 3: Secant Method")
    print("Function: x**2 - 4, Initial guesses: x0=1, x1=3")
    result = solver.secant_method("x**2 - 4", 1, 3, tol=1e-6, max_iter=100)
    if result.get('root') is not None:
        print(f"✓ Root found: {result['root']:.6f} (Expected: 2.0)")
        print(f"  Iterations: {result['iterations']}, Error: {result['error']:.2e}")
    else:
        print(f"✗ Failed: {result.get('error', 'Unknown error')}")
    print()
    
    # Test 4: Newton-Raphson Method
    print("Test 4: Newton-Raphson Method")
    print("Function: cos(x) - x, Initial guess: x0=1")
    result = solver.newton_raphson_method("cos(x) - x", 1, tol=1e-6, max_iter=100)
    if result.get('root') is not None:
        print(f"✓ Root found: {result['root']:.6f} (Expected: ~0.739)")
        print(f"  Iterations: {result['iterations']}, Error: {result['error']:.2e}")
    else:
        print(f"✗ Failed: {result.get('error', 'Unknown error')}")
    print()
    
    # Test 5: Fixed Point Iteration
    print("Test 5: Fixed Point Iteration Method")
    print("Function: sqrt(2) [solving x = sqrt(2), i.e., x^2 = 2]")
    result = solver.fixed_point_iteration("sqrt(2)", 1, tol=1e-6, max_iter=100)
    if result.get('root') is not None:
        print(f"✓ Root found: {result['root']:.6f} (Expected: ~1.414)")
        print(f"  Iterations: {result['iterations']}, Error: {result['error']:.2e}")
    else:
        print(f"✗ Failed: {result.get('error', 'Unknown error')}")
    print()
    
    # Test 6: Modified Secant Method
    print("Test 6: Modified Secant Method")
    print("Function: x**3 - x - 2, Initial guess: x0=1.5, delta=0.01")
    result = solver.modified_secant_method("x**3 - x - 2", 1.5, delta=0.01, tol=1e-6, max_iter=100)
    if result.get('root') is not None:
        print(f"✓ Root found: {result['root']:.6f} (Expected: ~1.521)")
        print(f"  Iterations: {result['iterations']}, Error: {result['error']:.2e}")
    else:
        print(f"✗ Failed: {result.get('error', 'Unknown error')}")
    print()
    
    print("="*70)
    print("TESTING COMPLETE")
    print("="*70 + "\n")


def demonstrate_convergence():
    """Demonstrate convergence behavior"""
    
    solver = ZOFSolver()
    
    print("\n" + "="*70)
    print("CONVERGENCE DEMONSTRATION: x^3 - x - 2 = 0")
    print("="*70 + "\n")
    
    # Compare different methods on the same problem
    test_function = "x**3 - x - 2"
    
    methods = [
        ("Bisection", lambda: solver.bisection_method(test_function, 1, 2)),
        ("Regula Falsi", lambda: solver.regula_falsi_method(test_function, 1, 2)),
        ("Secant", lambda: solver.secant_method(test_function, 1, 2)),
        ("Newton-Raphson", lambda: solver.newton_raphson_method(test_function, 1.5)),
        ("Modified Secant", lambda: solver.modified_secant_method(test_function, 1.5)),
    ]
    
    print(f"{'Method':<20} {'Root':<15} {'Iterations':<12} {'Error':<15}")
    print("-"*70)
    
    for name, method_func in methods:
        result = method_func()
        if result.get('root') is not None:
            print(f"{name:<20} {result['root']:<15.10f} {result['iterations']:<12} {result['error']:<15.2e}")
        else:
            print(f"{name:<20} {'Failed':<15} {'-':<12} {'-':<15}")
    
    print("\n" + "="*70 + "\n")


def test_edge_cases():
    """Test some edge cases and special scenarios"""
    
    solver = ZOFSolver()
    
    print("\n" + "="*70)
    print("TESTING EDGE CASES")
    print("="*70 + "\n")
    
    # Test 1: Linear function
    print("Test 1: Linear function (2*x - 4 = 0)")
    result = solver.bisection_method("2*x - 4", 0, 5)
    if result.get('root') is not None:
        print(f"✓ Root: {result['root']:.6f} (Expected: 2.0)")
    else:
        print(f"✗ Failed: {result.get('error', 'Unknown error')}")
    print()
    
    # Test 2: Transcendental function
    print("Test 2: Transcendental (exp(x) - 3*x = 0)")
    result = solver.newton_raphson_method("exp(x) - 3*x", 1)
    if result.get('root') is not None:
        print(f"✓ Root: {result['root']:.6f}")
    else:
        print(f"✗ Failed: {result.get('error', 'Unknown error')}")
    print()
    
    # Test 3: Function with multiple roots (we find one)
    print("Test 3: Multiple roots (x**2 - 4 = 0, finding positive root)")
    result = solver.bisection_method("x**2 - 4", 0, 3)
    if result.get('root') is not None:
        print(f"✓ Root: {result['root']:.6f} (Expected: 2.0)")
    else:
        print(f"✗ Failed: {result.get('error', 'Unknown error')}")
    print()
    
    print("="*70 + "\n")


if __name__ == "__main__":
    print("\n🧪 ZOF SOLVER - COMPREHENSIVE TESTING SUITE\n")
    
    # Run all tests
    test_all_methods()
    demonstrate_convergence()
    test_edge_cases()
    
    print("✅ All tests completed!\n")
    print("If you see roots and no errors, the implementation is working correctly.")
    print("You can now use ZOF_CLI.py or run the web app with: python app.py\n")

