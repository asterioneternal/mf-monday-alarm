from pathlib import Path
LINE = "My doctor prescribed eight hours of sleep and on Mondays the prescription beats the alarm - I missed the 9 a.m. but I can show you the paperwork."
def main():
    out = Path("/output"); out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
