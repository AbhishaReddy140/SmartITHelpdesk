
import json

ticket_json = '''
{
    "employee_id": 101,
    "department": "HR",
    "question": "My laptop is connected to Wi-Fi but internet is not working"
}
'''

# Convert JSON string into Python dictionary
ticket = json.loads(ticket_json)

# Print ticket details
print("Employee ID:", ticket["employee_id"])
print("Department:", ticket["department"])
print("Question:", ticket["question"])

# Create response dictionary
response = {
    "employee_id": ticket["employee_id"],
    "detected_category": "Network",
    "suggested_action": "Check Wi-Fi connection and restart the network adapter."
}

# Convert dictionary back to formatted JSON
print("\nAI Assistant Response:")
print(json.dumps(response, indent=4))

# D2: FAQ Knowledge Base

faq = {
    "password reset": "Use the company password reset portal. Never share your password with anyone.",

    "wifi internet": "Check whether Wi-Fi is enabled, reconnect to the approved network, and restart the network adapter. Contact IT if the issue continues.",

    "software access": "Raise an access request through the approved company service desk and include the business reason.",

    "laptop overheating": "Save your work, close unnecessary applications, keep ventilation areas clear and contact IT support if overheating continues.",

    "locked account": "Use the approved account unlock process or contact the IT service desk. Do not share passwords or one-time codes."
}

# Ask the user a question
question = input("\nEnter your IT issue: ").lower().replace("wi-fi", "wifi")

# Search the FAQ
found = False

for keyword, answer in faq.items():
    if keyword in question or all(word in question for word in keyword.split()):
        print("\nVerified Answer:")
        print(answer)
        found = True
        break

if not found:
    print("I could not find a verified answer. Please contact the IT service desk.")

# D3: Rule-Based Agent Workflow

def helpdesk_agent(question):
    question = question.lower().replace("wi-fi", "wifi")

    category = "Unknown"
    action = "I could not find a verified answer. Please contact the IT service desk."
    status = "Escalate to IT"

    # Classify the issue
    if "wifi" in question or "internet" in question or "network" in question:
        category = "Network"
    elif "password" in question or "login" in question or "account" in question:
        category = "Access"
    elif "laptop" in question or "overheating" in question or "hardware" in question:
        category = "Hardware"
    elif "software" in question or "application" in question:
        category = "Software"

    # Search the FAQ knowledge base
    for keyword, answer in faq.items():
        if keyword in question or all(word in question for word in keyword.split()):
            action = answer
            status = "Guidance Found"
            break

    # Return JSON response
    return {
        "category": category,
        "action": action,
        "status": status
    }


# Test the agent
user_question = input("\nAsk the Helpdesk Agent: ")

agent_response = helpdesk_agent(user_question)

print("\nAgent Response:")
print(json.dumps(agent_response, indent=4))
# Explanation:
# This is a rule-based AI agent.
# It uses keywords to identify the issue category.
# It searches the FAQ knowledge base for approved guidance.
# If no answer is found, it recommends contacting IT.
# A real LLM-powered agent would use a language model
# and controlled tools to understand and handle requests.
