import re

NUM = {
    "zero","one","two","three","four","five","six","seven","eight","nine",
    "ten","eleven","twelve","thirteen","fourteen","fifteen","sixteen",
    "seventeen","eighteen","nineteen","twenty","thirty","forty","fifty",
    "sixty","seventy","eighty","ninety","hundred","thousand",
}
IRREG = {"women": "woman", "men": "man", "people": "person", "children": "child"}
FOLD = {"smiling": "smile"}
STOP = {
    "a","an","the","of","to","in","on","at","for","and","or","but",
    "is","are","was","were","be","been","am","it","its","this","that",
    "they","there","i","you","he","she","we","me","my","your","our",
    "these","those","all","what","have","has","not",
    "his","her","their","them",
}
START = {
    "they","there","the","a","an","i","you","he","she","we","these","those",
    "all","what","are","am","is","in","on","at","it","its","not","and","or",
    "but","have","has","this","that","was","were",
}

def canon(tok):
    t = tok.lower().replace("'", "")
    t = FOLD.get(t, t)
    t = IRREG.get(t, t)
    if t in NUM or t in STOP:
        return t
    if len(t) > 5 and t.endswith("ing"):
        t = t[:-3]
        if len(t) > 2 and t[-1] == t[-2] and t[-1] not in "aeiou":
            t = t[:-1]
    elif len(t) > 4 and t.endswith("ed"):
        t = t[:-2]
        if t.endswith("i"):
            t = t[:-1] + "y"
    elif len(t) > 4 and t.endswith(("ches", "shes", "xes", "sses", "zzes")):
        t = t[:-2]
    elif len(t) > 3 and t.endswith("s") and not t.endswith("ss"):
        t = t[:-1]
    return IRREG.get(t, t)

def bags(line):
    raw = re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?", line)
    digits = sorted(re.findall(r"\d+(?:\.\d+)?", line))
    nums, words = [], []
    for i, tok in enumerate(raw):
        low = tok.lower().replace("'", "")
        if low in NUM:
            nums.append(low)
            continue
        if i == 0 and low in START:
            continue
        c = canon(tok)
        if c in STOP or c in NUM:
            continue
        words.append(c)
    return digits, sorted(nums), sorted(words), "".join(words)

def gate(source, mouthed):
    a, b = bags(source), bags(mouthed)
    if a[0] == b[0] and a[1] == b[1] and (a[2] == b[2] or a[3] == b[3]):
        return ("send", [])
    labels = ("digit", "number", "word")
    moved = [labels[i] for i in range(3) if a[i] != b[i]]
    return ("hold", moved) if moved else ("send", [])

