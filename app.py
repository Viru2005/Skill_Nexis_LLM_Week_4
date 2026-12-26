import gradio as gr
from assistant_core import Assistant, sample_paths

def load(files):
    try:
        paths = files or sample_paths()
        if len(paths) < 3:
            raise ValueError("Please provide at least three documents.")
        bot = Assistant(paths)
        names = sorted({p.doc for p in bot.passages})
        return bot, gr.update(choices=names, value=names[0]), [], "Loaded " + str(len(names)) + " documents."
    except Exception as exc:
        return None, gr.update(choices=[], value=None), [], "Load failed: " + str(exc)

def ask(question, history, bot):
    if not question or not question.strip():
        return "", history or []
    history = list(history or [])
    if bot is None:
        answer = "Load at least three valid documents first."
    else:
        try:
            answer, _, seconds = bot.answer(question)
            answer += f"\n\nResponse time: {seconds*1000:.1f} ms"
        except Exception as exc:
            answer = "Error: " + str(exc)
    history.extend([{"role":"user","content":question},{"role":"assistant","content":answer}])
    return "", history

def generate(bot, doc, mode):
    if bot is None or not doc:
        return "Load documents and select one first."
    try:
        return bot.summary(doc) if mode == "summary" else bot.practice(doc)
    except Exception as exc:
        return "Error: " + str(exc)

with gr.Blocks(title="AI Study & Knowledge Assistant") as demo:
    gr.Markdown("# AI Study & Knowledge Assistant\nLocal document-grounded, extractive study assistant.")
    bot = gr.State(None)
    uploads = gr.File(label="Upload 3+ PDF, TXT or MD documents (optional)", file_count="multiple", type="filepath", file_types=[".pdf",".txt",".md"])
    load_btn = gr.Button("Load uploaded documents or sample documents")
    status = gr.Textbox(label="Status", interactive=False)
    doc = gr.Dropdown(label="Selected document", choices=[])
    chat = gr.Chatbot(type="messages", label="Study chat")
    question = gr.Textbox(label="Ask a question")
    send = gr.Button("Ask")
    clear = gr.Button("Clear chat")
    summary = gr.Button("Summarize selected document")
    practice = gr.Button("Generate five practice questions")
    output = gr.Textbox(label="Study tools", lines=12)
    load_btn.click(load, [uploads], [bot, doc, chat, status])
    send.click(ask, [question, chat, bot], [question, chat])
    question.submit(ask, [question, chat, bot], [question, chat])
    clear.click(lambda: [], None, chat)
    summary.click(lambda b,d: generate(b,d,"summary"), [bot,doc], output)
    practice.click(lambda b,d: generate(b,d,"practice"), [bot,doc], output)

if __name__ == "__main__":
    demo.launch()
