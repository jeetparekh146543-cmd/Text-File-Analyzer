# Text File Analyzer

A menu-driven Python application to display and back up a text file, count lines/words/characters, list unique words, count word frequencies, search for a word, extract email IDs with regular expressions, and save a timestamped report.

## Run
Requires Python 3.8 or newer. No third-party packages are needed.

```bash
python main.py
```

Enter `sample.txt` when prompted, or provide another text file path.

## Menu
1. Display file
2. Backup file
3. File statistics
4. Unique words
5. Word frequency and top five
6. Search a word
7. Extract email IDs
8. Save report
0. Exit

## Counting rules
- Case-insensitive word counting.
- Punctuation is excluded from word tokens.
- Email addresses are removed before word analysis.
- Character count includes spaces and newline characters.
- Backup refuses to overwrite the original or an existing backup.
- Report saving refuses to overwrite the original input.

## Project files
- `main.py`: menu and user interaction.
- `analyzer.py`: `TextFileAnalyzer` class, file operations, email extraction and report generation.
- `word_analysis.py`: word cleaning, frequency and unique-word functions.
- `sample.txt`: sample input with made-up email addresses.
- `backup.txt`: copy of the sample input.
- `report.txt`: example timestamped report.
- `screenshots/`: add your actual application screenshots here.

## Modules used
`re`, `datetime`, `pathlib`, `shutil`, `collections.Counter`, plus the user-defined `word_analysis` module.
