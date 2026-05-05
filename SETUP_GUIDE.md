# AI Recipe Generator - Complete Setup Guide

This guide will walk you through setting up and running the AI Recipe Generator project from scratch.

---

## Prerequisites

- Windows 10/11 or macOS/Linux
- Internet connection
- A code editor (VS Code recommended)
- Git installed

---

## Step 1: Install Python

### Windows:
1. Go to https://www.python.org/downloads/
2. Click on the latest Python version (3.10 or higher)
3. Download the Windows installer
4. Run the installer and **IMPORTANT**: Check the box "Add Python to PATH"
5. Click "Install Now"
6. Verify installation by opening Command Prompt/PowerShell and typing:
   ```
   python --version
   ```
   You should see the Python version (e.g., Python 3.10.x)

### macOS:
1. Python may be pre-installed. Check by opening Terminal and typing:
   ```
   python3 --version
   ```
2. If not installed, use Homebrew:
   ```
   brew install python3
   ```

### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3 python3-pip
```

---

## Step 2: Install Git

### Windows:
1. Go to https://git-scm.com/download/win
2. Download the installer and run it
3. Follow the installation wizard (default settings are fine)
4. Verify by opening Command Prompt and typing:
   ```
   git --version
   ```

### macOS:
```bash
brew install git
```

### Linux:
```bash
sudo apt install git
```

---

## Step 3: Clone the Repository

Open Command Prompt/Terminal and run:

```bash
git clone https://github.com/Rahul-Tapure/AI-Recipe-Generator.git
cd AI-Recipe-Generator
```

This downloads the project to your computer.

---

## Step 4: Create a Virtual Environment

A virtual environment is a isolated Python space for this project. This is important to avoid conflicts with other projects.

### Windows (PowerShell):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If you get an error about execution policies, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try the activate command again.

### Windows (Command Prompt):
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

### macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

**Success indicator**: Your command line should now show `(venv)` at the beginning.

---

## Step 5: Upgrade pip (Package Manager)

This ensures you have the latest package installer:

### Windows:
```powershell
python -m pip install --upgrade pip
```

### macOS/Linux:
```bash
python3 -m pip install --upgrade pip
```

---

## Step 6: Install Dependencies

Install all required Python packages from the `requirements.txt` file:

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- TensorFlow (AI/machine learning library)
- NumPy (numerical computing)
- Werkzeug (security utilities)

**Wait time**: This may take 5-10 minutes as TensorFlow is large.

---

## Step 7: Verify Installation

Check if all packages are installed correctly:

```bash
pip list
```

You should see:
- Flask
- TensorFlow
- NumPy
- werkzeug

---

## Step 8: Run the Project

Start the Flask application:

```bash
python app.py
```

You should see output like:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

---

## Step 9: Access the Application

1. Open your web browser
2. Go to: **http://localhost:5000**
3. You should see the Recipe Generator homepage

---

## Step 10: Use the Application

1. **Sign Up**: Create a new account
   - Click "Sign Up"
   - Enter username and password
   - Click "Sign Up"

2. **Login**: Use your credentials
   - Enter username and password
   - Click "Login"

3. **Generate Recipes**: On the dashboard
   - Enter a recipe seed word (e.g., "cake", "pasta", "salad")
   - Click "Generate Recipe"
   - The AI will generate recipe instructions!

---

## Stopping the Application

To stop the server, press **Ctrl+C** in your terminal.

---

## Troubleshooting

### Error: "python: command not found"
- Python may not be in PATH
- Reinstall Python and check "Add Python to PATH" during installation

### Error: "pip: command not found"
- Try: `python -m pip` instead of just `pip`

### Error: "ModuleNotFoundError: No module named 'tensorflow'"
- Run: `pip install -r requirements.txt` again
- Wait for TensorFlow to fully download and install

### Error: "Port 5000 already in use"
- Another application is using port 5000
- Change the port in `app.py` by finding the line `app.run(debug=True)` and change it to `app.run(debug=True, port=5001)`

### Error: "venv: command not found"
- Try: `python -m venv venv` instead of just `venv`

### Cannot access http://localhost:5000
- Make sure the Flask server is still running
- Check the terminal for error messages
- Try: `http://127.0.0.1:5000` instead

---

## Project Structure

```
AI-Recipe-Generator/
├── app.py                          # Main Flask application
├── users.py                        # User authentication
├── dataset.csv                     # Training data
├── recipe_generation_model.h5      # AI model
├── tokenizer.pkl                   # Text tokenizer
├── requirements.txt                # Dependencies
├── README.md                        # Project info
├── static/
│   └── style.css                   # Styling
└── templates/
    ├── index.html                  # Homepage
    ├── login.html                  # Login page
    ├── signup.html                 # Sign up page
    └── dashboard.html              # Recipe generation page
```

---

## Deactivating Virtual Environment

When you're done, deactivate the virtual environment:

```bash
deactivate
```

---

## Running Again Later

Next time you want to run the project:

1. Open Terminal/Command Prompt
2. Navigate to the project folder: `cd path/to/AI-Recipe-Generator`
3. Activate virtual environment:
   - Windows PowerShell: `.\venv\Scripts\Activate.ps1`
   - Windows CMD: `venv\Scripts\activate.bat`
   - macOS/Linux: `source venv/bin/activate`
4. Run the app: `python app.py`
5. Open browser to http://localhost:5000

---

## Additional Notes

- **Note on npm**: This project uses Flask (Python), NOT Node.js/npm. npm is for JavaScript projects. We're using Python's `pip` instead.
- The AI model requires significant computing power. Initial load may take a moment.
- Keep the Flask terminal window open while using the application
- Database files (`users.db`) will be created automatically on first run

---

## Need Help?

- Check the terminal output for error messages
- Review the Troubleshooting section above
- Visit the GitHub repo: https://github.com/Rahul-Tapure/AI-Recipe-Generator

Good luck! 🍳🤖
