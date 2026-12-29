import gradio as gr
from dotenv import load_dotenv
import os

load_dotenv(override=True)

from reasearch_manger import ResearchManager
from style import CSS, FORCE_LIGHT, theme

STEPS = ["Planning searches", "Searching the web", "Writing the report", "Sending the email"]
# Start of each status message from ResearchManager -> steps finished at that point
PROGRESS = {
    "Starting research": 0,
    "Searches planned": 1,
    "Searches complete": 2,
    "Report written": 3,
    "Email sent": 4,
}
EMPTY = "### Your report will appear here\nEnter a topic above. A run can take a few minutes."


def trail(done=-1, failed=False, trace_url=None):
    items = ""
    for i, step in enumerate(STEPS):
        state = "done" if i < done else ("failed" if failed else "active") if i == done else ""
        items += f'<li class="{state}">{step}</li>'
    link = f'<a class="trace" href="{trace_url}" target="_blank">View trace</a>' if trace_url else ""
    return f'<ol class="trail">{items}</ol>{link}'


async def run(query: str):
    if not query.strip():
        raise gr.Error("Enter a topic first.")

    done, url, report = 0, None, "### Working on it\nThe report shows here when the run finishes."
    busy = gr.update(value="Researching...", interactive=False)
    ready = gr.update(value="Start research", interactive=True)
    yield trail(done, trace_url=url), report, busy

    try:
        async for update in ResearchManager().run(query):
            key = next((k for k in PROGRESS if update.startswith(k)), None)
            if done < len(STEPS) and key:
                done = PROGRESS[key]
                if "Trace: " in update:
                    url = update.split("Trace: ")[1]
            else:
                report = update
            yield trail(done, trace_url=url), report, busy
    except Exception as e:
        message = f"### Stopped while {STEPS[min(done, 3)].lower()}\n`{type(e).__name__}: {e}`"
        yield trail(done, True, url), message, ready
        return

    yield trail(done, trace_url=url), report, ready


with gr.Blocks(title="Deep Research") as ui:
    gr.Markdown("# Deep Research\nAsk a question. Get a written report, also sent to your email.", elem_id="title")
    with gr.Row(elem_id="ask"):
        query = gr.Textbox(show_label=False, placeholder="What do you want to research?",
                           elem_id="query", scale=5, container=False)
        button = gr.Button("Start research", variant="primary", elem_id="go", scale=1)
    with gr.Row():
        with gr.Column(scale=1, min_width=220):
            progress = gr.HTML(trail())
        with gr.Column(scale=4):
            report = gr.Markdown(EMPTY, elem_id="report")

    for trigger in (button.click, query.submit):
        trigger(run, inputs=query, outputs=[progress, report, button])

if __name__ == "__main__":
    ui.launch(theme=theme, css=CSS, head=FORCE_LIGHT)