# AI Recipe Generator

An intelligent recipe generation application built with Flask and TensorFlow that uses deep learning to generate unique recipe instructions.

## Features

- **AI-Powered Recipe Generation**: Uses a trained neural network model to generate recipe instructions based on seed text
- **User Authentication**: Secure user registration and login system
- **Dashboard**: User-friendly dashboard to generate and view recipes
- **SQLite Database**: Stores user information and preferences

## Project Structure

```
├── app.py                          # Flask application and main routes
├── users.py                        # User authentication logic
├── dataset.csv                     # Training dataset for the model
├── sample_recipes.csv              # Sample recipes
├── model_building.ipynb            # Jupyter notebook for model training
├── recipe_generation_model.h5      # Pre-trained TensorFlow model
├── requirements.txt                # Python dependencies
├── static/
│   └── style.css                   # CSS styling
└── templates/
    ├── index.html                  # Home page
    ├── login.html                  # Login page
    ├── signup.html                 # Sign up page
    └── dashboard.html              # User dashboard
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/AI-Recipe-Generator.git
cd AI-Recipe-Generator-main
```

2. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Flask application:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Sign up for an account or login with existing credentials

4. Use the dashboard to generate recipes using AI

## Requirements

- Python 3.7+
- Flask
- TensorFlow/Keras
- SQLite3
- NumPy

See `requirements.txt` for all dependencies.

## Model

The recipe generation model is a TensorFlow/Keras neural network trained on recipe data. The model predicts the next word in a sequence to generate complete recipe instructions.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Created as an AI Recipe Generator project.
