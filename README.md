# Skill Nexis – LLM Development Week 4

## Assignment 4: AI Assistant Evaluation
Run `python evaluate.py` to reproduce the 20-question evaluation (10 direct, 5 multi-passage, 5 absent). See `evaluation_report.md` and `evaluation_results.json` for metrics, answers, citations and timings. The included report was generated on the development machine; timings vary. Correctness uses expected keywords; source accuracy is approximated by expected-source coverage, not a full semantic assessment. Review the failed case and extra citations manually.

## Major project: AI Study & Knowledge Assistant
A local Gradio study assistant using TF-IDF retrieval and extractive, source-grounded answers. No external API or generative LLM is required. This is a lightweight retrieval-based baseline, not a neural language model. It returns relevant passages rather than synthesizing new prose. Summaries are extractive and practice questions are fill-in-the-blank. Retrieval uses only the current question; chat history is displayed but not used for retrieval, preventing old document sources from leaking into new answers. Loading documents resets the chat. Uploaded document instructions are treated as text, never executed. Relevance thresholds are heuristic and may miss unsupported or paraphrased questions.

## Windows setup (PowerShell)
Install Python 3.11 and Git if needed. Extract the ZIP, open the extracted folder in VS Code, and run:
```powershell
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```
Open the local URL printed in the terminal (usually http://127.0.0.1:7860). If activation is blocked, run `Set-ExecutionPolicy -Scope Process Bypass` then activate again.

Click **Load uploaded documents or sample documents** to load the three included notes. Or upload at least three distinct text-based PDF, TXT or MD files and click Load. Scanned PDFs require OCR before upload. PDF references use actual page numbers; TXT/MD pages are separated by form-feed characters (the sample notes use these). Other text files are treated as one page. Invalid files and duplicate names are rejected. The app is intended for local use.

## Demo (2–3 minutes)
See `demo_script.md` for a recording walkthrough. Record the running application with your screen recorder; no video is included.

## Files
- `app.py`: Gradio interface
- `assistant_core.py`: loading, retrieval, citations, summaries and practice questions
- `documents/`: three original sample course notes
- `evaluate.py`, `evaluation_cases.json`: evaluation runner and test set
- `evaluation_report.md`, `evaluation_results.json`: generated report and detailed results
- `demo_script.md`: demonstration walkthrough
