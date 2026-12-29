# Deep Research

A multi-agent research assistant. Enter a topic and it plans web searches, runs them in parallel, writes a detailed report and emails it to you.

Built with the OpenAI Agents SDK and Gradio.

## How it works

1. **Planner agent** turns your question into a set of search terms.
2. **Search agent** searches the web and summarizes each result, in parallel.
3. **Writer agent** combines the summaries into a Markdown report.
4. **Email agent** sends the report by email, or sends a Pushover notification if email is turned off.

The web page shows the progress of each step, then the finished report.

## Project structure

```
agents/
  app.py                 Web interface (start here)
  style.py               Theme and CSS
  reasearch_manger.py    Runs the agents in order
  planner_agent.py
  search_agent.py
  writer_agent.py
  email_agent.py
  messenger.py           SMTP email and Pushover
  simple.py              Minimal interface
notebooks/               Experiments
```

## Setup

You need [uv](https://docs.astral.sh/uv/) and an OpenAI API key.

```bash
git clone https://github.com/YOUR_USERNAME/deep-research.git
cd deep-research
uv sync
```

Create a `.env` file in the project root:

```
OPENAI_API_KEY=your-key

# Optional
DEFULT_MODEL_NAME=gpt-5.4-mini
HOW_MANY_SEARCHES=5

# Email (set USE_EMAIL=false to use Pushover instead)
USE_EMAIL=true
EMAIL_ADDRESS=you@example.com
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_APP_PASSWORD=your-app-password

# Pushover
PUSHOVER_USER=your-user-key
PUSHOVER_TOKEN=your-app-token

# Login for the web page
APP_USER=choose-a-username
APP_PASSWORD=choose-a-password
```

Emails are sent from `EMAIL_ADDRESS` to the same address.

## Run

```bash
uv run agents/app.py
```

Then open http://localhost:7860.

## Deploy on Render

- Build command: `uv sync --frozen`
- Start command: `uv run agents/app.py`
- Add the variables from `.env` in the Render dashboard.

Free Render web services block SMTP ports, so set `USE_EMAIL=false` there.

## Notes

- Each run uses paid OpenAI API calls, including web search.
- The report appears only after the notification step succeeds.
- Never commit your `.env` file.
