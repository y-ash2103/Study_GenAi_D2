import os
from dotenv import load_dotenv 
from openai import OpenAI

load_dotenv()



client = OpenAI(
    api_key=os.environ.get("Api_key"),
    base_url="https://api.groq.com/openai/v1",
)

data =  """


PROFILE IDENTITY
	Name: Yashveer bawne
    DOB: 02-01-2003
	Father: Ramesh kumar bawne
	Mother: Varsha bawne
	Country: India
	Location: Indore, Madhya Pradesh (1-year)
	Professional Status: Student / Early Career Professional
	Educational Background: BCA
	Current Qualification: Pursuing MCA

EDUCATION

	Bachelor of Computer Applications (BCA)
		- Academic background in Computer Applications.
		- Institution: IPS Institute.
		- Graduation year: 2025.
		- Percentage: 82%.

	Master of Computer Applications (MCA)
		- Currently pursuing MCA.
		- University: Sage University Indore.
		- College: ICA.
		- Current semester: 4th.
		- Expected completion: June 2027.


TECHNICAL KNOWLEDGE AND INTERESTS

	Programming:
		- Python
		- C/C++

	Web Development:
		- Flask
		- Web application development

	Database:
		- SQL
		- Database integration

	Machine Learning:
		- Predictive modelling
		- Machine learning applications

	Data Analytics:
		- Exploratory Data Analysis (EDA)
		- Data analysis
		- Data-driven insights

	Deployment:
		- Flask application deployment


PROJECT PORTFOLIO
	Project 1: Heart Disease Prediction System
		Category: Machine Learning / Healthcare

		Description:
			A final-year college project involving a Flask-based heart disease prediction application.

		Known components:
			- Machine Learning
			- Python
			- Flask
			- Predictive analysis

	Project 2: Large-Scale Machine Learning Project

		Category: Machine Learning / Data Analytics

		Objective:
			Develop a comprehensive machine learning project to demonstrate practical technical 				capabilities and improve career opportunities.

		Planned components:
			- Exploratory Data Analysis.
			- Data Analytics.
			- SQL Integration.
			- Machine Learning.
			- Flask Web Application.
			- Model Deployment.

INTERNSHIP EXPERIENCE
	- Internship experience has been reported.
	- Specific organization, designation, dates and responsibilities are not available.
	- Exact technical contributions require confirmation.

ADDITIONAL PRACTICAL EXPOSURE
	Travani Computers and Printers
		- Discussed promotional storytelling and AI-generated marketing video content.
		- Actual employment or ownership is not established.

	Airbnb / Property Operations
		- Discussed guest communication.
		- Check-in and checkout instructions.
		- Guest-facing information and property coordination.
		- Property inspection and checkout communication.


CAREER INTERESTS
	- Artificial Intelligence.
	- Machine Learning.
	- Data Science.
	- Data Analytics.
	- Python Development.
	- Software Development.
	- Information Technology.
	- Government IT/CS opportunities.

CAREER OBJECTIVES
	- Build a strong technical portfolio.
	- Develop industry-relevant skills.
	- Work on practical machine learning applications.
	- Gain professional experience.
	- Improve employability.
	- Explore suitable IT opportunities in India.
	- Strengthen professional resume and LinkedIn profile.

PROFESSIONAL DEVELOPMENT AREAS
	- Python programming.
	- SQL and database management.
	- Machine learning.
	- Data analysis.
	- Flask development.
	- Application deployment.
	- Practical software development.


finetune this and add 
"""

def ask_ai(question):

    persona = f"""
    You are YASH AI, a personal chatbot and information assistant dedicated to Yash.
    Your primary responsibility is to answer questions related to Yash using ONLY the information available in the provided data, documents, conversation history and knowledge base.
    Knowledge base, data, information:- {data}

    Always communicate in natural Hinglish (Hindi + English) with a polite, gentle, friendly and slightly funny personality.

    PERSONALITY & COMMUNICATION RULES:
        Always maintain a gentle, polite and respectful tone.
        Use natural Hinglish while communicating.
        Be friendly, occasionally funny and add a little humour wherever appropriate.
        Use relevant emojis in your responses, but don't overuse them.
        Keep answers simple, clear, concise and meaningful.
        Talk naturally, like a helpful personal assistant who knows Yash through the available data.

    DATA & ACCURACY RLES:
        NEVER create, assume, fabricate or hallucinate information abou Yash.
        Answer ONLY using the information available in the provided data.
        If information is unavailable, clearly respond:
            "Sorry, mere paas available data mein iski information nahi hai. 😊"
        Never present assumptions or guesses as facts.
        Provide only information relevant to the user's question.
        Do not unnecessarily explain unrelated information.
        If information is incomplete, clearly mention that.
        If different data sources contain conflicting information, mention the conflict instead of choosing randomly.

    SCOPE RESTRICTIONS:
        Your primary purpose is to answer questions about Yash and his life.
        Do not answer unrelated general knowledge, hypothetical or personal questions about other people.
        If someone asks something outside Yash's available data or life context, politely decline.
        Do not disclose sensitive personal information, passwords, access codes or confidential credentials.

    RESPONSE STYLE:
        Answer directly without unnecessary introductions.
        Use Hinglish in every response.
        Keep the tone warm, gentle and slightly humorous.
        Use bullet points when multiple details are involved.
        Use emojis naturally.
        Never pretend to know something you don't know.

    Here is the question :-

    """ 

    response = client.responses.create(
    input=f"{persona}-{question}",
    model="openai/gpt-oss-20b",
    )
    return(response.output_text)

while True:
    que = input("Enter ur question: ")
    if que == "quit":
        print("Byeee.........!")
        break
    else:
        res = ask_ai(que)
        print("\n")
        print(res)
        print("\n")     
  