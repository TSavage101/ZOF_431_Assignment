# Zero of Functions (ZOF) Solver

A comprehensive Python application implementing six numerical methods for finding roots of nonlinear equations. The project includes both a CLI application and a modern web interface.

## 🎯 Features

### Numerical Methods Implemented
1. **Bisection Method** - Interval bisection approach
2. **Regula Falsi (False Position)** - Linear interpolation method
3. **Secant Method** - Uses two initial points without derivatives
4. **Newton-Raphson Method** - Fast convergence using derivatives
5. **Fixed Point Iteration** - Solves x = g(x) form
6. **Modified Secant Method** - Uses perturbation instead of two points

### Components
- **CLI Application** (`ZOF_CLI.py`) - Interactive command-line interface
- **Web GUI** (`app.py` + `templates/index.html`) - Beautiful, responsive web interface
- **Detailed Iteration Display** - Shows complete computational steps
- **Error Handling** - Comprehensive validation and error messages

## 📋 Requirements

```
Python 3.8+
Flask==3.0.0
numpy==1.24.3
sympy==1.12
Werkzeug==3.0.1
```

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ZOF_Project.git
cd ZOF_Project
```

2. **Create virtual environment (optional but recommended)**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 💻 Usage

### CLI Application

Run the command-line interface:
```bash
python ZOF_CLI.py
```

Follow the interactive prompts to:
1. Select a numerical method
2. Enter your function (e.g., `x**3 - x - 2`)
3. Provide method-specific parameters
4. Set tolerance and maximum iterations
5. View detailed iteration results

**Example Session:**
```
Select a numerical method: 1 (Bisection)
Enter function f(x) = x**3 - x - 2
Enter lower bound a: 1
Enter upper bound b: 2
Maximum iterations: 100
Tolerance: 1e-6
```

### Web Application

1. **Start the server:**
```bash
python app.py
```

2. **Open your browser:**
Navigate to `http://localhost:5000`

3. **Use the interface:**
- Select a method from the dropdown
- Enter your function
- Fill in required parameters
- Adjust tolerance and iterations
- Click "Solve" to see results

## 📊 Function Syntax

The application accepts standard mathematical notation:

| Operation | Syntax | Example |
|-----------|--------|---------|
| Power | `**` | `x**2` |
| Multiplication | `*` | `3*x` |
| Division | `/` | `x/2` |
| Exponential | `exp(x)` | `exp(x) - 3` |
| Sine | `sin(x)` | `sin(x)` |
| Cosine | `cos(x)` | `cos(x) - x` |
| Square Root | `sqrt(x)` | `sqrt(x) - 2` |
| Natural Log | `log(x)` | `log(x) + x` |

**Example Functions:**
- `x**3 - x - 2` (cubic equation)
- `cos(x) - x` (transcendental equation)
- `exp(x) - 3*x` (exponential equation)
- `x**2 - 4` (simple quadratic)

## 🎓 Method-Specific Requirements

### Bisection & Regula Falsi
- **Required:** Lower bound (a) and upper bound (b)
- **Condition:** f(a) and f(b) must have opposite signs
- **Example:** For `x**3 - x - 2`, use a=1, b=2

### Secant Method
- **Required:** Two initial guesses (x₀, x₁)
- **Note:** No derivative needed
- **Example:** x₀=1, x₁=2

### Newton-Raphson
- **Required:** One initial guess (x₀)
- **Note:** Automatically computes derivative
- **Example:** x₀=1.5

### Fixed Point Iteration
- **Required:** Initial guess (x₀)
- **Important:** Enter g(x) where x = g(x)
- **Example:** For x² - 2 = 0, use g(x) = `sqrt(2)` or `(x + 2/x)/2`

### Modified Secant
- **Required:** Initial guess (x₀) and perturbation (δ)
- **Default δ:** 0.01
- **Example:** x₀=1.5, δ=0.01

## 📁 Project Structure

```
ZOF_Project/
├── ZOF_CLI.py                 # Command-line application
├── app.py                     # Flask web application
├── requirements.txt           # Python dependencies
├── README.md                  # Documentation
├── ZOF_hosted_webGUI_link.txt # Deployment information
├── templates/
│   └── index.html            # Web interface HTML/CSS
└── static/                    # (Optional) Additional assets
```

## 🌐 Deployment

### Quick Deploy to Render.com

1. **Add gunicorn to requirements.txt:**
```bash
echo "gunicorn==21.2.0" >> requirements.txt
```

2. **Push to GitHub:**
```bash
git add .
git commit -m "Initial commit"
git push origin main
```

3. **Deploy on Render:**
- Go to https://render.com
- Create new Web Service
- Connect GitHub repository
- Set build command: `pip install -r requirements.txt`
- Set start command: `gunicorn app:app`
- Deploy!

### Alternative: PythonAnywhere

1. Sign up at https://www.pythonanywhere.com
2. Upload files or clone from GitHub
3. Configure web app to use Flask
4. Install requirements
5. Set WSGI configuration
6. Reload and test

## 🧪 Testing

### Test the CLI:
```bash
python ZOF_CLI.py
# Try: Method 1, f(x) = x**3 - x - 2, a=1, b=2
```

### Test the Web App:
```bash
python app.py
# Open browser to http://localhost:5000
# Test all 6 methods with different functions
```

### Example Test Cases:

| Function | Method | Parameters | Expected Root |
|----------|--------|------------|---------------|
| x**3 - x - 2 | Bisection | a=1, b=2 | ~1.521 |
| cos(x) - x | Newton-Raphson | x₀=1 | ~0.739 |
| x**2 - 4 | Secant | x₀=1, x₁=3 | 2.0 |
| exp(x) - 3*x | Regula Falsi | a=0, b=2 | ~0.619 |

## 📝 Output Format

### CLI Output
- Detailed iteration table
- Final root value
- Function evaluation at root
- Error estimate
- Number of iterations

### Web Output
- Summary card with final results
- Interactive iteration table
- Visual feedback with animations
- Error and warning messages

## 🎨 Web Interface Features

- **Responsive Design** - Works on desktop and mobile
- **Modern UI** - Beautiful gradient backgrounds
- **Real-time Validation** - Input checking
- **Dynamic Forms** - Method-specific inputs
- **Helpful Examples** - Function syntax guide
- **Loading Indicators** - Visual feedback
- **Error Handling** - Clear error messages

## 🔧 Troubleshooting

### Common Issues:

**"f(a) and f(b) must have opposite signs"**
- Solution: Choose different bounds where the function crosses zero

**"Derivative too small"**
- Solution: Try a different initial guess for Newton-Raphson

**"Method diverging"**
- Solution: Check your g(x) formulation for Fixed Point or use different initial guess

**"Invalid function"**
- Solution: Check syntax (use `**` for power, `*` for multiplication)

### Module Import Errors:
```bash
pip install --upgrade -r requirements.txt
```

## 👨‍💻 Author

**CSC431 Assignment Project**
- Implementation: 6 Numerical Methods
- Technologies: Python, Flask, HTML/CSS, JavaScript
- Features: CLI + Web GUI

## 📄 License

This is an academic project for CSC431 - Numerical Analysis course.

## 🙏 Acknowledgments

- Numerical Analysis Course Materials
- Flask Documentation
- SymPy Documentation
- Mathematical Methods References

## 📞 Support

For issues or questions:
1. Check the README troubleshooting section
2. Verify all dependencies are installed
3. Test with provided example cases
4. Review function syntax guide

---

**Note:** Update `ZOF_hosted_webGUI_link.txt` with your actual deployment URL and GitHub repository link before submission.

