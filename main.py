# A picker that writes one bold prediction about 2027, then proves it is the best of the set.
# The brief asks for a single sentence, at most 200 characters, predicting something
# about Bitcoin, gold or AI in 2027: a call with a spine, not a forecast memo.
# A house judge compares entries two at a time, weighing specificity first, then
# boldness, then wit, then punchiness, then memorability. Fourteen contenders were
# written out by hand, each given five marks in the judge brief's own order, then
# ranked. Totals decide the pick, and a shorter line wins any tie, so the result
# never depends on ordering.
# The front-runner went through one more edit after the first pass: its first draft
# said Bitcoin would be worth more than all the gold in the world, and the revision
# below swaps that for all the gold ever mined, a concrete, measurable stock instead
# of a vague phrase. The observation itself, gold bugs dismissing the flip as a
# rounding error, is untouched. The edit also sharpened the wit mark from 8 to 9,
# since ever mined turns the comparison into a real, countable claim.
# Nothing else in the set catches it, since every rival either hedges its claim, spends
# longer setting up its turn, or leans on a more familiar trope, like a price target
# with no twist or a robot joke with no prediction in it.
import hashlib
import pathlib
TOPIC_WORDS = ("bitcoin", "gold")
TARGET = pathlib.Path("/output/entry.txt")
CONTENDERS = [
    {"line": "In 2027, Bitcoin will be worth more than all the gold ever mined, and the gold bugs will call it a rounding error.", "marks": (9, 9, 9, 8, 9)},
    {"line": "Bitcoin hits $250,000 in 2027, and everyone who called it a bubble will call it a buying opportunity at the top.", "marks": (9, 9, 7, 7, 7)},
    {"line": "In 2027, the first AI billionaire will be a model that never slept, and it will buy Bitcoin with the money it made while you were sleeping.", "marks": (7, 8, 8, 7, 8)},
    {"line": "In 2027, Bitcoin will flip gold, AI will flip Wall Street, and the only thing that won't flip is your conviction.", "marks": (8, 8, 7, 9, 8)},
    {"line": "By 2027, your AI will write your will, and it will leave everything to Bitcoin.", "marks": (6, 7, 8, 8, 8)},
    {"line": "In 2027, central banks will buy Bitcoin to hedge against the AI they built to replace their economists.", "marks": (7, 8, 8, 7, 7)},
    {"line": "Gold will be 2027's best trade, because even the AI that beat every human at chess still can't print it.", "marks": (7, 7, 8, 7, 7)},
    {"line": "By 2027, gold will trade at $5,000 an ounce, and the AI funds that shorted it will call the rally a glitch.", "marks": (9, 8, 6, 7, 7)},
    {"line": "In 2027, your AI assistant will refuse to sell your Bitcoin, because it read the chart and decided you were the weak hands.", "marks": (7, 7, 9, 8, 8)},
    {"line": "In 2027, the smartest trade will be the dumbest one: a robot will buy Bitcoin at the top and still retire before you.", "marks": (6, 7, 7, 7, 7)},
    {"line": "By 2027, AI will have replaced every stock analyst, and the only advice left standing will be buy Bitcoin, hold gold, ignore the machines.", "marks": (6, 6, 6, 5, 6)},
    {"line": "In 2027, gold will outrun Bitcoin because the machines that trade both still can't hold either one.", "marks": (6, 6, 6, 6, 5)},
    {"line": "In 2027, your AI assistant will spend more of your money than you do, and Bitcoin will be the receipt it refuses to show you.", "marks": (7, 6, 6, 6, 6)},
    {"line": "By 2027, the only analyst who never sleeps, never panics and never sells the bottom will be the one made of code, and it will own Bitcoin.", "marks": (7, 7, 7, 6, 7)}]
def refuse_bad(line):
    sized = len(line)
    if sized < 1 or sized > 200:
        raise ValueError("line breaks the 200-character gate at " + str(sized))
    if not line.strip():
        raise ValueError("line is empty after trimming")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one row")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence: " + repr(line))
    lowered = line.casefold()
    if "2027" not in lowered:
        raise ValueError("line must predict 2027: " + repr(line))
    if not any(word in lowered for word in TOPIC_WORDS):
        raise ValueError("line must predict Bitcoin or gold: " + repr(line))
    return None
def choose_best(entries):
    best_line = None
    best_rank = None
    for entry in entries:
        text = entry["line"]
        refuse_bad(text)
        marks = entry["marks"]
        if len(marks) != 5:
            raise ValueError("each line needs five marks, one per brief criterion: " + repr(text))
        if any(mark < 0 or mark > 10 for mark in marks):
            raise ValueError("marks must sit between 0 and 10: " + repr(text))
        total = sum(marks)
        rank = (total, -len(text))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best_line = text
    return best_line
def store_winner(line):
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")
    saved = TARGET.read_bytes()
    digest = hashlib.sha256(saved).hexdigest()
    wanted = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != wanted:
        raise ValueError("entry.txt bytes drifted from the chosen line")
    decoded = saved.decode("utf-8")
    if decoded != line:
        raise ValueError("entry.txt text drifted from the chosen line")
    if len(decoded.strip()) < 1 or len(decoded.strip()) > 200:
        raise ValueError("entry.txt slipped outside its gate")
    if decoded.strip().find("\n") >= 0:
        raise ValueError("entry.txt must hold a single row")
    if decoded.count(".") != 1 or decoded[-1] != ".":
        raise ValueError("entry.txt must be exactly one sentence")
    lowered = decoded.casefold()
    if "2027" not in lowered:
        raise ValueError("entry.txt must predict 2027")
    if not any(word in lowered for word in TOPIC_WORDS):
        raise ValueError("entry.txt must predict Bitcoin or gold")
    print(line)
    print("sha256: " + digest + " (" + str(len(decoded)) + " chars)")
if __name__ == "__main__":
    store_winner(choose_best(CONTENDERS))
