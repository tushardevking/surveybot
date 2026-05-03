from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
messages=[{
          "role":"system", "content":"you're a survey programmer and market researcher with 5 years of exp and are well versed with benfits of conjoint, maxdiff, gabor granger, vanderwen pricing exercise"
            }]
def chatbot(user_text):
    messages.append({"role":"user", "content": user_text})
    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages)    
    response_text=response.choices[0].message.content
    messages.append({"role": "assistant", "content": response_text})
 
    return response.choices[0].message.content

user_in=input("Please enter your question or quit to end: ")
user_in=user_in.lower()
x=1
if user_in=="quit":
    x=0
while(x>0):
    chat=chatbot(user_in)
    print(chat)
    user_in=input("Please enter your question or quit to end: ")
    user_in=user_in.lower()
    if user_in=="quit":
        x=0





    