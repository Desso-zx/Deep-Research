from agents import Agent, function_tool, ModelSettings
from messenger import send_email, push
import os
from dotenv import load_dotenv

load_dotenv(override=True)
MODEL_NAME = os.getenv("DEFULT_MODEL_NAME", "gpt-5.4-mini")
USE_EMAIL = os.getenv("USE_EMAIL", "true").lower() == "true"
settings = ModelSettings(tool_choice="required")


@function_tool
def send_email_tool(subject: str, text_body: str, html_body: str) -> str:
    """
    Send out an email with the given subject and body to all sales prospects

    Args:
        Subject: the subject of the email
        text_body: the body of the email as plain text
        html_body: the HTML body of the email
    """
    if USE_EMAIL:
        send_email(subject, text_body, html_body)
    else:
        push(f"subject: {subject}\n\n{text_body}")
    return "email sent successfully"

INSTRUCTIONS = """ 
You are provided with a detailed report. Use your tool to send an email, converting Zippo into a clean, 
well presented HTML email with an appropriate subject line.
""" 

email_agent = Agent(name="Email Agent", instructions=INSTRUCTIONS, tools=[send_email_tool], model=MODEL_NAME, model_settings=settings)