from flask import Flask, render_template, request
import PyPDF2



app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload():

    # Resume file
    file = request.files['resume']

    # Job description text
    job_description = request.form['job_description']

    if file:

        pdf_reader = PyPDF2.PdfReader(file)

        text = ""

        # Extract text from PDF
        for page in pdf_reader.pages:
            text += page.extract_text()

        # Clean text
        text = text.replace("\n", " ")

        # Skills list
        skills = [
            "chatgpt",
            "Python",
            "Java",
            "SQL",
            "Machine Learning",
            "HTML",
            "CSS",
            "JavaScript",
            "Flask"
            
        ]
           
           # agr job description  me skills hai  aur hamare skill array mai wo skill nahi hai to  hmara resume analzyer usko check nahi krega , if we have to check then we have to add that skill in our skill array and then it will be checked in our resume analyzer.
    

        # Lists
        matched_skills = []
        missing_skills = []

        # Skill matching logic
        for skill in skills:

            if skill.lower() in text.lower() and skill.lower() in job_description.lower():
                matched_skills.append(skill)

            elif skill.lower() in job_description.lower():
                missing_skills.append(skill)

        # Score calculation
        required_skills = []
        for skill in skills:
            if skill.lower() in job_description.lower():
                required_skills.append(skill)

        if len(required_skills) > 0:
            score = (len(matched_skills) / len(required_skills)) * 100
        else:
          score = 0


# # AI Suggestion Logic

    if score < 40:
        suggestion = """
    Your resume needs improvement.
    Try adding more relevant technical skills and projects.
    """

    elif score >= 40 and score < 70:
        suggestion = "You should improve your resume by learning or adding these skills: "
        suggestion += ", ".join(missing_skills)

    else:
        suggestion = """
        Excellent resume!
        Your profile strongly matches the job description.
    """


# Send data to result.html
    return render_template(
        'result.html',
        score=round(score),
        found_skills=matched_skills,
        missing_skills=missing_skills,
        suggestion=suggestion
)

    return "No file uploaded"


if __name__ == '__main__':
    app.run(debug=True)

