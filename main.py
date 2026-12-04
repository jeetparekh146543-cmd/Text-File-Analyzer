from analyzer import TextFileAnalyzer

def main():
    filename = input("Enter file name: ").strip()
    try:
        analyzer = TextFileAnalyzer(filename)
        analyzer.load()
    except FileNotFoundError:
        print("File not found. Please check the file name.")
        return
    except (PermissionError, OSError) as exc:
        print(f"Could not read file: {exc}")
        return

    if not analyzer.text:
        print("The input file is empty. Analysis results will be empty.")

    while True:
        print("""
===== TEXT FILE ANALYZER =====
1. Display file
2. Backup file
3. File statistics
4. Unique words
5. Word frequency
6. Search a word
7. Extract email IDs
8. Save report
0. Exit
""")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                analyzer.display()
            elif choice == "2":
                name = input("Enter backup file name: ").strip()
                print(analyzer.backup(name))
            elif choice == "3":
                s = analyzer.statistics()
                print(f"Lines      : {s['lines']}")
                print(f"Words      : {s['words']}")
                print(f"Characters : {s['characters']}")
            elif choice == "4":
                print(", ".join(analyzer.unique_words()) or "No words found.")
            elif choice == "5":
                freq = analyzer.word_frequency()
                if not freq:
                    print("No words found.")
                else:
                    for word, count in freq.items():
                        print(f"{word}: {count}")
                    print("\\nFive most frequent words:")
                    for word, count in analyzer.top_five():
                        print(f"{word}: {count}")
            elif choice == "6":
                word = input("Enter word: ").strip()
                if word:
                    print(f"'{word.lower()}' occurs {analyzer.search_word(word)} times.")
                else:
                    print("Please enter a word.")
            elif choice == "7":
                print("\\n".join(analyzer.extract_emails()) or "No email IDs found.")
            elif choice == "8":
                name = input("Enter report file name [report.txt]: ").strip() or "report.txt"
                print(analyzer.save_report(name))
            elif choice == "0":
                print("Thank you for using Text File Analyzer.")
                break
            else:
                print("Invalid choice. Please enter a number from 0 to 8.")
        except (OSError, ValueError) as exc:
            print(f"Operation could not be completed: {exc}")

if __name__ == "__main__":
    main()
