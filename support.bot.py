import requests

endpoint="https://test.cognitiveservices.azure.com/language/:query-knowledgebases?projectName=CourseKnowledgeBase&api-version=2021-10-01&deploymentName=production"
api_key=""
headers={
    "Ocp-Apim-Subscription-Key": api_key,
    "Content-Type": "application/json"
}
#what is difference between AZ-900 and AZ-104 exam?

def ask_question_answer(question: str):
    data={
        "question":question,
        "top":1        
    }
    response=requests.post(endpoint,headers=headers,json=data)
    result=response.json()
    if "answers" in result and len(result["answers"]) > 0:
        return result["answers"][0]["answer"]
    else:
        return "No answer found or API error."
    #return result["answers"][0]

print("💬 My Support Bot (type 'exit' to quit)")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye! 👋")
        break
    answer = ask_question_answer(user_input)
    print(f"Bot: {answer}")
