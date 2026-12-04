from pathlib import Path
from datetime import datetime
import shutil
import re
from word_analysis import prepare_words, word_counts, unique_sorted_words

EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")

class TextFileAnalyzer:
    def __init__(self, filename):
        self.path = Path(filename)
        self.text = ""

    def load(self):
        if not self.path.is_file():
            raise FileNotFoundError(self.path)
        self.text = self.path.read_text(encoding="utf-8")
        return self.text

    def display(self):
        print("\n----- FILE CONTENTS -----")
        print(self.text, end="" if self.text.endswith("\n") or not self.text else "\n")
        print("-------------------------")

    def backup(self, destination):
        if not str(destination).strip():
            raise ValueError("Backup file name cannot be empty.")
        target = Path(destination)
        if target.resolve() == self.path.resolve():
            raise ValueError("Backup must not be the original file.")
        if target.exists():
            raise FileExistsError(f"{target} already exists; choose another name.")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(self.path, target)
        return f"Backup created: {target}"

    def analysis_text(self):
        return EMAIL_PATTERN.sub(" ", self.text)

    def statistics(self):
        return {"lines": len(self.text.splitlines()),
                "words": len(prepare_words(self.analysis_text())),
                "characters": len(self.text)}

    def unique_words(self):
        return unique_sorted_words(self.analysis_text())

    def word_frequency(self):
        return word_counts(self.analysis_text())

    def top_five(self):
        return self.word_frequency().most_common(5)

    def search_word(self, word):
        query = prepare_words(word)
        return self.word_frequency().get(query[0], 0) if query else 0

    def extract_emails(self):
        return EMAIL_PATTERN.findall(self.text)

    def build_report(self):
        stats = self.statistics()
        freq = self.word_frequency()
        stamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
        lines = ["TEXT FILE ANALYZER REPORT", "=" * 40,
                 f"Source file : {self.path}", f"Generated   : {stamp}", "",
                 "FILE STATISTICS", f"Lines      : {stats['lines']}",
                 f"Words      : {stats['words']}", f"Characters : {stats['characters']}",
                 "", "UNIQUE WORDS", ", ".join(self.unique_words()) or "None",
                 "", "WORD FREQUENCY"]
        lines.extend(f"{w}: {n}" for w, n in freq.items())
        lines += ["", "TOP FIVE WORDS"]
        lines.extend(f"{w}: {n}" for w, n in self.top_five())
        lines += ["", "EMAIL ADDRESSES"] + (self.extract_emails() or ["None found"])
        return "\n".join(lines) + "\n"

    def save_report(self, destination):
        if not str(destination).strip():
            raise ValueError("Report file name cannot be empty.")
        target = Path(destination)
        if target.resolve() == self.path.resolve():
            raise ValueError("Report must not overwrite the input file.")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(self.build_report(), encoding="utf-8")
        return f"Report saved to {target}"
