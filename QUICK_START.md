# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Test the CLI
```bash
python ZOF_CLI.py
```

**Try this example:**
- Select method: `1` (Bisection)
- Function: `x**3 - x - 2`
- Lower bound: `1`
- Upper bound: `2`
- Press Enter for default tolerance and iterations

### Step 3: Launch Web Interface
```bash
python app.py
```

Then open: **http://localhost:5000**

## 📝 Quick Examples

### Example 1: Finding the root of x³ - x - 2 = 0
**Expected root:** ~1.521

**CLI:**
```
Method: Bisection
Function: x**3 - x - 2
a: 1
b: 2
```

**Web:** Same inputs in the form

---

### Example 2: Solving cos(x) = x
**Expected root:** ~0.739

**CLI:**
```
Method: Newton-Raphson
Function: cos(x) - x
x0: 1
```

---

### Example 3: Finding √2 (root of x² - 2 = 0)
**Expected root:** ~1.414

**CLI (Bisection):**
```
Method: Bisection
Function: x**2 - 2
a: 1
b: 2
```

**CLI (Fixed Point):**
```
Method: Fixed Point
Function: sqrt(2)  or  (2/x + x)/2
x0: 1
```

---

## 🎯 Function Syntax Cheatsheet

| Math | Syntax |
|------|--------|
| x² | `x**2` |
| x³ | `x**3` |
| √x | `sqrt(x)` |
| eˣ | `exp(x)` |
| ln(x) | `log(x)` |
| sin(x) | `sin(x)` |
| cos(x) | `cos(x)` |
| tan(x) | `tan(x)` |

---

## ⚡ Quick Deployment

### Render.com (Free Tier):
1. Push to GitHub
2. Go to render.com → New Web Service
3. Connect repo
4. Build: `pip install -r requirements.txt`
5. Start: `gunicorn app:app`
6. Deploy!

Your app will be live at: `https://yourapp.onrender.com`

---

## 💡 Tips

1. **For Bisection/Regula Falsi:** Make sure f(a) and f(b) have opposite signs
2. **For Newton-Raphson:** Choose initial guess close to the actual root
3. **For Fixed Point:** Rearrange f(x) = 0 into x = g(x) form carefully
4. **Tolerance:** Smaller = more accurate but more iterations (1e-6 is good default)

---

## 🐛 Troubleshooting

**"Module not found" error:**
```bash
pip install --upgrade -r requirements.txt
```

**Port 5000 already in use:**
```bash
# Edit app.py, change the last line to:
app.run(debug=True, host='0.0.0.0', port=5001)
```

**Function syntax error:**
- Use `**` for powers: `x**2` not `x^2`
- Use `*` for multiplication: `3*x` not `3x`

---

## 📚 More Help

See the full [README.md](README.md) for detailed documentation.

---

**Happy Root Finding! 🎉**

