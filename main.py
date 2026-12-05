
# Step 2: Improved CFG Parser

from nltk import CFG, ChartParser, pos_tag, word_tokenize

RULES = """
S -> NP VP | S Conj S
NP -> Det N | Det Adj N | Pronoun | PropN
NP -> NP PP | NP Conj NP
VP -> VIntr | VTr NP | VP PP
VP -> Modal VBase | Modal VBase NP
PP -> P NP
Conj -> 'and'
"""

POS_MAP = {
    "DT": "Det", "JJ": "Adj",
    "NN": "N", "NNS": "N",
    "NNP": "PropN", "NNPS": "PropN",
    "PRP": "Pronoun", "IN": "P"
}

POS_FIXES = {"beautiful": "JJ", "ran": "VBD", "slept": "VBD"}

TRANSITIVE = {
    "chase", "chased", "see", "saw",
    "cook", "cooked", "prepare", "prepared"
}

PAST_FORMS = {"slept", "ran", "saw", "went", "ate", "found"}

def parse_sentence(sentence):
    tokens = word_tokenize(sentence)
    tags = [(w, POS_FIXES.get(w.lower(), t))
            for w, t in pos_tag(tokens)]

    lexical = set()

    for word, tag in tags:
        w = word.lower()

        if tag in POS_MAP:
            lexical.add(f"{POS_MAP[tag]} -> '{w}'")

        if tag.startswith("VB"):
            category = "VTr" if w in TRANSITIVE else "VIntr"
            lexical.add(f"{category} -> '{w}'")

            if tag == "VB" and w not in PAST_FORMS:
                lexical.add(f"VBase -> '{w}'")

        if tag == "MD":
            lexical.add(f"Modal -> '{w}'")

    grammar = CFG.fromstring(RULES + "\n" + "\n".join(sorted(lexical)))
    trees = list(ChartParser(grammar).parse(
        [w.lower() for w in tokens]
    ))

    return tags, trees

print("Improved CFG Parser is ready!")
if __name__ == "__main__":
    sentence = input("Enter a sentence: ")
    try:
        tags, trees = parse_sentence(sentence)
        print("POS Tags:", tags)
        print("Number of parses:", len(trees))
        for tree in trees:
            tree.pretty_print()
    except ValueError:
        print("No parse")
