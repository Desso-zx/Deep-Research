"""Theme and CSS for the research app. Colors live in :root so they are easy to change."""
import gradio as gr

# One light look, even when the OS is in dark mode
FORCE_LIGHT = """<script>
const u = new URL(window.location);
if (u.searchParams.get('__theme') !== 'light') {
  u.searchParams.set('__theme', 'light'); window.location.replace(u);
}
</script>"""

theme = gr.themes.Base(
    font=[gr.themes.GoogleFont("Source Serif 4"), "Georgia", "serif"],
).set(
    body_background_fill="#E7EEEA",
    body_text_color="#14233B",
    block_background_fill="transparent",
    block_border_width="0px",
    input_background_fill="#FFFFFF",
    button_primary_background_fill="#14233B",
    button_primary_background_fill_hover="#2846A0",
    button_primary_text_color="#FFFFFF",
)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,800&display=swap');

:root { --ink:#14233B; --paper:#FFFFFF; --cobalt:#2846A0; --marigold:#F2B632; --line:#B9CBC2; }

.gradio-container { max-width: 1100px !important; margin: auto !important; }

#title h1 { font-family:'Bricolage Grotesque',sans-serif; font-weight:800;
  font-size:clamp(2.4rem,6vw,4.2rem); line-height:1; letter-spacing:-.03em; margin:32px 0 8px; }
#title p { font-size:1.1rem; margin:0; }

#ask { align-items:stretch; border-bottom:3px solid var(--ink); padding-bottom:20px; }
#query textarea { font-size:1.25rem; border:2px solid var(--ink); border-radius:4px; }
#query textarea:focus { outline:4px solid var(--marigold); }
#go { font-family:'Bricolage Grotesque',sans-serif; font-size:1.1rem; border-radius:4px; }

.trail { list-style:none; margin:0; padding:0; }
.trail li { position:relative; padding:0 0 22px 34px; opacity:.55; }
.trail li::before { content:""; position:absolute; left:0; top:4px; width:14px; height:14px;
  border:2px solid var(--ink); border-radius:50%; background:var(--paper); }
.trail li:not(:last-child)::after { content:""; position:absolute; left:8px; top:22px; bottom:0;
  width:2px; background:var(--line); }
.trail li.done, .trail li.active, .trail li.failed { opacity:1; }
.trail li.done::before { background:var(--ink); }
.trail li.active { font-weight:700; }
.trail li.active::before { background:var(--marigold); animation:pulse 1.2s infinite; }
.trail li.failed::before { background:#B3261E; border-color:#B3261E; }
.trace { color:var(--cobalt) !important; text-decoration:underline; }
@keyframes pulse { 50% { box-shadow:0 0 0 6px rgba(242,182,50,.35); } }
@media (prefers-reduced-motion: reduce) { .trail li.active::before { animation:none; } }

#report { background:var(--paper); border-top:8px solid var(--cobalt);
  padding:32px clamp(18px,4vw,56px); min-height:420px; line-height:1.7; }
#report h1, #report h2, #report h3 { font-family:'Bricolage Grotesque',sans-serif; }
"""