from flask import Flask, render_template, request
import os
from PyPDF2 import PdfReader

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # max 16 MB upload

# Required skills for analysis
required_skills = ["python", "flask", "aws",
                   "sql", "html", "css", "javascript"]

# Home Page


@app.route('/')
def index():
    return render_template('index.html')

# Upload + Analyze Resume


@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['resume']

    if file:
        # Save uploaded file
        if not os.path.exists(app.config['UPLOAD_FOLDER']):
            os.makedirs(app.config['UPLOAD_FOLDER'])
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        # Extract text from PDF
        reader = PdfReader(filepath)
        text = ""
        for page in reader.pages:
            text += page.extract_text()

        # Analyze skills
        resume_text = text.lower()
        found_skills = [
            skill for skill in required_skills if skill in resume_text]

        # Calculate score
        score = int((len(found_skills) / len(required_skills)) * 100)

        return render_template('result.html',
                               text=text[:1500],   # display first 1500 chars
                               skills=found_skills,
                               score=score)

    return "No file uploaded", 400


if __name__ == "__main__":
    app.run(debug=True)
