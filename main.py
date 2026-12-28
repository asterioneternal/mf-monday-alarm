from pathlib import Path
LINE = "Monday ate my alarm, my backup alarm, and the snooze button's dignity — I woke up to my smoke detector politely asking if I wanted toast."
def main():
    out = Path("/output"); out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
