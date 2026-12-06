# One Line, 2027: fourteen hand-written predictions about Bitcoin in 2027,
# scored against the judge's brief and reduced to the sharpest one.
#
# The brief wants a single sentence of at most 200 characters that predicts
# something about Bitcoin, gold or AI in 2027. The house judge compares two
# entries at a time with no ties, weighing specificity first, then boldness,
# then wit, then punchiness, then memorability.
#
# Every contender below was written by hand and marked out of ten on those
# five measures, in that order. The winner is the highest total; a shorter
# line wins a tie, so the pick never depends on the order the lines sit in.
#
# The winner was revised once after the first run. Its first draft said
# Bitcoin would be worth more than all the gold in the world; the revision
# says all the gold ever mined instead, a concrete stock you can count
# rather than a vague phrase, and its wit mark rose from 8 to 9 on the
# strength of it. The turn itself, gold bugs calling the flip a rounding
# error, was not touched.
#
# The rest of the set cannot catch it: the price-target lines have no twist,
# the robot lines carry no real prediction, and the hedged ones read like
# the forecast memos the brief warns against.
import hashlib
import pathlib

OUT_PATH = pathlib.Path("/output/entry.txt")
SUBJECTS = ("bitcoin", "gold", "ai")
YEAR = "2027"
MEASURES = ("specific", "bold", "witty", "punchy", "memorable")

CANDIDATE_LINES = [
    ("In 2027, Bitcoin will be worth more than all the gold ever mined, and the gold bugs will call it a rounding error.", (9, 9, 9, 8, 9)),
    ("Bitcoin hits $250,000 in 2027, and everyone who called it a bubble will call it a buying opportunity at the top.", (9, 9, 7, 7, 7)),
    ("In 2027, the first AI billionaire will be a model that never slept, and it will buy Bitcoin with the money it made while you were sleeping.", (7, 8, 8, 7, 8)),
    ("In 2027, Bitcoin will flip gold, AI will flip Wall Street, and the only thing that won't flip is your conviction.", (8, 8, 7, 9, 8)),
    ("By 2027, your AI will write your will, and it will leave everything to Bitcoin.", (6, 7, 8, 8, 8)),
    ("In 2027, central banks will buy Bitcoin to hedge against the AI they built to replace their economists.", (7, 8, 8, 7, 7)),
    ("Gold will be 2027's best trade, because even the AI that beat every human at chess still can't print it.", (7, 7, 8, 7, 7)),
    ("By 2027, gold will trade at $5,000 an ounce, and the AI funds that shorted it will call the rally a glitch.", (9, 8, 6, 7, 7)),
    ("In 2027, your AI assistant will refuse to sell your Bitcoin, because it read the chart and decided you were the weak hands.", (7, 7, 9, 8, 8)),
    ("In 2027, the smartest trade will be the dumbest one: a robot will buy Bitcoin at the top and still retire before you.", (6, 7, 7, 7, 7)),
    ("By 2027, AI will have replaced every stock analyst, and the only advice left standing will be buy Bitcoin, hold gold, ignore the machines.", (6, 6, 6, 5, 6)),
    ("In 2027, gold will outrun Bitcoin because the machines that trade both still can't hold either one.", (6, 6, 6, 6, 5)),
    ("In 2027, your AI assistant will spend more of your money than you do, and Bitcoin will be the receipt it refuses to show you.", (7, 6, 6, 6, 6)),
    ("By 2027, the only analyst who never sleeps, never panics and never sells the bottom will be the one made of code, and it will own Bitcoin.", (7, 7, 7, 6, 7)),
]


def check_line(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("line is " + str(len(text)) + " chars, the gate is 1 to 200")
    if text != text.strip() or not text.strip():
        raise ValueError("line must be non-blank with no edge whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single row, no line breaks")
    if text.count(".") != 1 or text[-1] != ".":
        raise ValueError("line must be exactly one sentence ending in a full stop: " + repr(text))
    folded = text.casefold()
    if YEAR not in folded:
        raise ValueError("line must name 2027: " + repr(text))
    if not any(subject in folded for subject in SUBJECTS):
        raise ValueError("line must be about Bitcoin, gold or AI: " + repr(text))


def check_marks(marks, text):
    if len(marks) != len(MEASURES):
        raise ValueError("each line needs one mark per measure (" + str(len(MEASURES)) + "): " + repr(text))
    for mark in marks:
        if mark < 0 or mark > 10:
            raise ValueError("marks run 0 to 10: " + repr(text))


def pick_winner(candidates):
    winning_text = None
    winning_key = None
    for text, marks in candidates:
        check_line(text)
        check_marks(marks, text)
        tally = 0
        for mark in marks:
            tally += mark
        key = (tally, -len(text))
        if winning_key is None or key > winning_key:
            winning_key = key
            winning_text = text
    return winning_text


def publish(text):
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(text, encoding="utf-8")
    written = OUT_PATH.read_bytes()
    fingerprint = hashlib.sha256(written).hexdigest()
    expected = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if fingerprint != expected:
        raise ValueError("entry.txt bytes do not match the winning line")
    roundtrip = written.decode("utf-8")
    if roundtrip != text:
        raise ValueError("entry.txt text does not match the winning line")
    check_line(roundtrip)
    print(text)
    print("sha256: " + fingerprint + " (" + str(len(roundtrip)) + " chars, " + str(len(roundtrip.split())) + " words)")


if __name__ == "__main__":
    publish(pick_winner(CANDIDATE_LINES))
