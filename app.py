from flask import Flask, render_template, request
import PyPDF2 ,re
from flask import send_file
from reportlab.pdfgen import canvas

     
latest_score = 0
latest_found_skills = []
latest_missing_skills = []
latest_resume_exp = 0
latest_job_exp = 0
latest_suggestion = ""



app = Flask(__name__)

@app.route('/download-report')
def download_report():

    pdf_file = "resume_report.pdf"

    c = canvas.Canvas(pdf_file)

    c.drawString(100, 800, "AI Resume Analyzer Report")

    c.drawString(100, 760, f"Resume Score: {latest_score}%")

    c.drawString(100, 720, "Skills Found:")

    y = 700

    for skill in latest_found_skills:
        c.drawString(120, y, f"- {skill}")
        y -= 20

    c.drawString(100, y - 20, "Missing Skills:")

    y -= 40

    for skill in latest_missing_skills:
        c.drawString(120, y, f"- {skill}")
        y -= 20

    c.drawString(
        100,
        y - 20,
        f"Required Experience: {latest_job_exp} years"
    )

    c.drawString(
        100,
        y - 50,
        f"Resume Experience: {latest_resume_exp} years"
    )

    c.drawString(
        100,
        y - 80,
        f"Suggestion: {latest_suggestion}"
    )

    c.save()

    return send_file(
        pdf_file,
        as_attachment=True
    )



@app.route('/')
def home():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload():
    global latest_score
    global latest_found_skills
    global latest_missing_skills
    global latest_resume_exp
    global latest_job_exp
    global latest_suggestion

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


        # Resume experience 

        resume_experience = re.findall(r'(\d+)\s+years', text.lower())


         # here we extract experience from job description
                    
        job_experience = re.findall(
            r'(\d+)\s+years',
            job_description.lower()
)
 
        resume_exp = 0
        job_exp = 0

        if resume_experience:
            resume_exp = int(resume_experience[0])

        if job_experience:
                job_exp = int(job_experience[0])


        if resume_exp >= job_exp:
            experience_status = "✅ Experience Matched"

        else:
           experience_status = "❌ Experience Not Matched"



        job_experience = re.findall(
    r'(\d+)\s+years',
    job_description.lower()
)



        # Skills list
        skills = [
            "chatgpt",
            "Python",
            "Java",
            "SQL",
            "Machine Learning",
            "HTML",
            "CSS",
            "Flask",
            "Django",
            "React",
            "Angular",
            "Node.js",
            "AWS"
            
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
            skills_score = (len(matched_skills) / len(required_skills)) * 100


        else:
            skills_score = 0 


        if resume_exp >= job_exp:
            experience_score = 100
        else:
            experience_score = 0      

    score = (skills_score + experience_score) / 2  

# # AI Suggestion Logic
    experience_match = resume_exp >= job_exp

    if score >=70 and experience_match:
        suggestion = """
     Excellent resume!
    Your profile strongly matches the job description.
    """

    elif score >= 70 and not experience_match:
        suggestion = f"""
    Your skills match the job requirements, but you need more experience.
    Required: {job_exp} years
    Found: {resume_exp} years
    """

    elif score >=40:
        suggestion = "You should improve your resume by learning or adding these skills: "
        suggestion += ", ".join(missing_skills)

    else:
        suggestion = """
    Your resume needs improvement.
    Try adding more relevant technical skills and projects.
    """
        

    if resume_exp >= job_exp:
        experience_status = "✅ Experience Matched"
    else:
        experience_status = "❌ Experience Not Matched" 


       


    latest_score = round(score)
    latest_found_skills = matched_skills
    latest_missing_skills = missing_skills
    latest_resume_exp = resume_exp
    latest_job_exp = job_exp
    latest_suggestion = suggestion

# Send data to result.html
    return render_template(
    
        'result.html',
        score=round(score),
    found_skills=matched_skills,
    missing_skills=missing_skills,
    resume_exp=resume_exp,
    job_exp=job_exp,
    suggestion=suggestion,
    experience_status=experience_status
       
);

    return "No file uploaded"



    pdf_file = "resume_report.pdf"

    c = canvas.Canvas(pdf_file)

    c.drawString(100, 750, "AI Resume Analyzer Report")

    c.save()

    return send_file(
        pdf_file,
        as_attachment=True
    )

if __name__ == '__main__':
    app.run(debug=True)

