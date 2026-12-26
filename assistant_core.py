"""Local, source-grounded study assistant. Extractive retrieval; no API key required."""
from pathlib import Path
from dataclasses import dataclass
import re
import time
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pypdf import PdfReader

SAMPLES = Path(__file__).parent / "documents"
STOP = set("a an the is are was were be to of in on for and or what which how why when does do did it its with from by as about explain describe tell me give can compare between their this that".split())

@dataclass
class Passage:
    doc: str
    page: int
    text: str

def tokens(s):
    return [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

def load_file(path):
    p = Path(path)
    if p.suffix.lower() == ".pdf":
        pages = [page.extract_text() or "" for page in PdfReader(str(p)).pages]
    elif p.suffix.lower() in {".txt", ".md"}:
        pages = p.read_text(encoding="utf-8").split("\f")
    else:
        raise ValueError("Only text-based PDF, TXT and MD files are supported.")
    passages = []
    for i, page in enumerate(pages, 1):
        for para in re.split(r"\n\s*\n", page):
            para = " ".join(para.split())
            if para:
                # Keep each paragraph as a passage; split unusually long ones.
                words = para.split()
                for j in range(0, len(words), 120):
                    passages.append(Passage(p.name, i, " ".join(words[j:j+120])))
    if not passages:
        raise ValueError(f"{p.name}: no extractable text (scans require OCR).")
    return passages

class Assistant:
    def __init__(self, paths):
        self.passages = []
        names = set()
        for p in paths:
            if Path(p).name in names:
                raise ValueError("Duplicate document names; rename files first.")
            names.add(Path(p).name)
            self.passages.extend(load_file(p))
        if not self.passages:
            raise ValueError("Load at least one document.")
        self.vectorizer = TfidfVectorizer(tokenizer=tokens, token_pattern=None, lowercase=False, ngram_range=(1,2))
        self.matrix = self.vectorizer.fit_transform([p.text for p in self.passages])

    def answer(self, question, history=None):
        start = time.perf_counter()
        q = question.strip()
        if not q:
            return "Please enter a question.", [], 0.0
        # Only current question is used for retrieval: history cannot contaminate sources.
        qt = set(tokens(q))
        scores = cosine_similarity(self.vectorizer.transform([q]), self.matrix)[0]
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        candidates = []
        for i in ranked:
            p = self.passages[i]
            overlap = qt & set(tokens(p.text))
            if scores[i] >= 0.06 and len(overlap) >= 1 and qt:
                candidates.append((i, overlap))
        if not candidates or scores[candidates[0][0]] < 0.12:
            return "I cannot answer this from the supplied documents.", [], time.perf_counter()-start
        # Greedy coverage selects complementary passages for multi-passage questions.
        selected, covered = [], set()
        for i, overlap in candidates:
            if not selected or (overlap - covered and scores[i] >= 0.06):
                selected.append(i)
                covered |= overlap
            if len(selected) == 3:
                break
        if len(covered) / max(1,len(qt)) < 0.30:
            return "I cannot answer this from the supplied documents.", [], time.perf_counter()-start
        refs = [self.passages[i] for i in selected]
        answer = "\n\n".join(f"{p.text} [{p.doc}, p. {p.page}]" for p in refs)
        return answer, refs, time.perf_counter()-start

    def summary(self, doc):
        ps = [p for p in self.passages if p.doc == doc]
        if not ps:
            return "Select a loaded document."
        # Extractive overview, in original page order.
        return "\n\n".join(f"{p.text} [{p.doc}, p. {p.page}]" for p in ps[:5])

    def practice(self, doc):
        ps = [p for p in self.passages if p.doc == doc]
        if not ps:
            return "Select a loaded document."
        # Grounded cloze questions; answers remain in the source.
        result = []
        for p in ps:
            for sentence in re.split(r"(?<=[.!?])\s+", p.text):
                words = re.findall(r"\b[A-Za-z][A-Za-z-]{4,}\b", sentence)
                choices = [w for w in words if w.lower() not in STOP]
                if not choices:
                    continue
                term = max(choices, key=len)
                blank = re.sub(r"\b"+re.escape(term)+r"\b", "____", sentence, count=1, flags=re.I)
                result.append(f"{len(result)+1}. Fill in the blank: {blank} [{p.doc}, p. {p.page}]")
                if len(result) == 5:
                    return "\n\n".join(result)
        return "\n\n".join(result) if result else "Not enough suitable text for practice questions."

def sample_paths():
    return sorted(SAMPLES.glob("*.txt"))
