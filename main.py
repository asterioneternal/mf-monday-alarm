from pathlib import Path
LINE = "Monday: I hit snooze four times, the bed filed for custody, and HR got an email saying I'm 'working from bed' - which, given the inbox, is technically true."
def main():
    out = Path("/output"); out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
