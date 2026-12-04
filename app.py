"""Phishing Tracker: command-line app."""

from src.analyzer import analyze
from src.retriever import load_indicators
from src.tracker import load_reports, save_report, setup_logging, summarize
from src.validator import validate_input

LABELS = {"1": "PHISHING", "2": "SUSPICIOUS", "3": "LIKELY_SAFE"}


def read_message():
    print("\nPaste the message. When finished, type END on its own line and press Enter.")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip().upper() == "END":
            break
        lines.append(line)
    return "\n".join(lines)


def ask_human_review(result):
    """Human-in-the-loop: the person confirms or corrects the AI's verdict."""
    answer = input("\nDo you agree with this verdict? (y = yes, n = no, s = skip): ").strip().lower()
    if answer == "y":
        return result["verdict"]
    if answer == "n":
        print("What should it be?  1 = PHISHING   2 = SUSPICIOUS   3 = LIKELY_SAFE")
        choice = input("Choice: ").strip()
        label = LABELS.get(choice)
        if label is None:
            print("Not a valid choice, so no correction was saved.")
        return label
    return None


def check_message(indicators):
    text = read_message()
    try:
        cleaned = validate_input(text)
    except ValueError as error:
        print(f"\nCould not check that: {error}")
        return

    result = analyze(cleaned, indicators)
    print("\n--- Result ---")
    print(f"Verdict:     {result['verdict']}  (confidence {result['confidence']})")
    print(f"Analyzed by: {result['mode']}")
    print(f"Indicators:  {', '.join(result['indicators']) or 'none found'}")
    print(f"Why:         {result['explanation']}")
    print("This is a decision aid, not a guarantee. When in doubt, contact the sender another way.")

    human_label = ask_human_review(result)
    if save_report(cleaned, result, human_label) is None:
        print("Warning: the report could not be saved.")
    else:
        print("Report saved.")


def show_history():
    reports = load_reports()
    if not reports:
        print("\nNo reports saved yet.")
        return
    stats = summarize(reports)
    print(f"\nTotal reports: {stats['total']}")
    for verdict, count in stats["counts"].items():
        print(f"  {verdict}: {count}")
    if stats["reviewed"]:
        print(f"Human agreed with the AI on {stats['agreed']} of {stats['reviewed']} reviewed reports.")
    print("\nMost recent:")
    for report in reports[-5:]:
        preview = report["message_preview"].replace("\n", " ")[:60]
        print(f"  [{report['verdict']}] {preview}...")


def main():
    setup_logging()
    try:
        indicators = load_indicators()
    except FileNotFoundError as error:
        print(f"Setup problem: {error}")
        return

    print("=== Phishing Tracker ===")
    print("Tip: test with fake messages. Do not paste real personal information.")
    while True:
        print("\n1) Check a message   2) View history   3) Quit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                check_message(indicators)
            elif choice == "2":
                show_history()
            elif choice == "3":
                print("Goodbye.")
                break
            else:
                print("Please enter 1, 2, or 3.")
        except KeyboardInterrupt:
            print("\nCancelled.")


if __name__ == "__main__":
    main()
