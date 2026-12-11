# CareerAI – AI-Powered Career & Internship Recommendation System

CareerAI is an AI-powered career guidance application that analyzes student resumes, recommends suitable internships, identifies missing technical skills, and generates personalized learning roadmaps.

## Features

- **Resume Analysis:** Extracts text and technical skills from PDF resumes.
- **AI-Based Matching:** Uses Sentence Transformers to compare resumes with internship descriptions.
- **Internship Recommendations:** Ranks internships based on profile relevance.
- **Skill Gap Analysis:** Identifies matched and missing skills.
- **Learning Roadmap:** Suggests topics to improve missing skills.
- **User Authentication:** Provides registration and login functionality.
- **Analytics Dashboard:** Displays skills and recommendation scores.
- **CSV Export:** Allows users to download career recommendation reports.

## Technology Stack

- Python
- Streamlit
- Pandas and NumPy
- Scikit-learn
- Sentence Transformers
- PyMuPDF
- Plotly
- SQLite

## Project Structure

```text
CareerAI/
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── matcher.py
├── recommender.py
├── skill_gap.py
├── roadmap.py
├── database.py
├── auth.py
├── analytics.py
├── report_generator.py
├── job_data.py
├── requirements.txt
└── tests/
    └── test_matcher.py
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/kowshik-777/CareerAI.git
cd CareerAI
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it on Windows:

```powershell
.venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Initialize the database:

```bash
python init_db.py
```

6. Run the application:

```bash
streamlit run app.py
```

## How It Works

1. Upload your resume in PDF format.
2. CareerAI extracts your technical skills.
3. Enter your desired career role.
4. The AI matching engine evaluates internship descriptions.
5. View recommendations and match scores.
6. Explore skill gaps and learning roadmaps.
7. Download your career report.

## Disclaimer

The current internship listings are demonstration data. Recommendation scores indicate profile similarity and are not probabilities of selection or employment.

## Future Enhancements

- Integration with real internship APIs.
- Improved resume parsing.
- Advanced recommendation algorithms.
- More learning resources.
- Cloud deployment.

## Author

**Kowshik Reddy**

GitHub: https://github.com/kowshik-777