"""Exact audit and printable dossier generator. Python 3.9+, standard library."""
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from sys import argv
from strategy import deck, boards
from audit import I, hit

ROOT = Path(__file__).resolve().parent
DOSSIERS = json.loads((ROOT / "rival-dossiers.json").read_text())
L = "ABCDEFG"

def subsets(n):
    for k in range(n + 1):
        yield from combinations(range(n), k)

def row(family, clue):
    if clue[0] == "structural":
        assert family == "Conic" and clue == ["structural", 0]
        return (0, 1, 0), 0
    kind, x, y = clue
    assert kind == "hit" and x in I and y in I
    s, p, q = x+y, x*y, x*x+y*y
    return {"Bilinear": ((s, 1), -p),
            "Circle": ((s, 1), -q),
            "Conic": ((p, s, 1), -q)}[family]

def rank(rows):
    A = [list(map(Fraction, r)) for r in rows]
    if not A:
        return 0
    k = 0
    for j in range(len(A[0])):
        i = next((i for i in range(k, len(A)) if A[i][j]), None)
        if i is None:
            continue
        A[k], A[i] = A[i], A[k]
        v = A[k][j]
        A[k] = [a/v for a in A[k]]
        for i in range(k+1, len(A)):
            v = A[i][j]
            A[i] = [a-v*b for a,b in zip(A[i], A[k])]
        k += 1
    return k

def check(d):
    clues = d["clues"]
    keep = tuple(d["keep"])
    target = tuple(d["target"])
    n = len(clues)
    if d["family"] == "deck":
        def fits(t, i):
            kind, x, y = clues[i]
            assert kind in ("hit", "miss") and x in I and y in I
            return ((x,y) in boards[deck.index(t)]) == (kind == "hit")
        def determines(S):
            return [t for t in deck if all(fits(t,i) for i in S)] == [target]
    else:
        rows = [row(d["family"], c) for c in clues]
        def fits(t, i):
            a, b = rows[i]
            return sum(x*y for x,y in zip(t,a)) == b
        def r(S):
            return rank([rows[i][0] for i in S])
        def determines(S):
            return r(S) == len(target)
        circuits = {S for S in subsets(n) if r(S) < len(S)
                    and all(r(tuple(j for j in S if j != i)) == len(S)-1 for i in S)}
        assert circuits == {tuple(S) for S in d["circuits"]}
        if "false_basis" in d:
            assert len(d["false_basis"]) == len(target)
            assert not determines(d["false_basis"])
    assert all(fits(target,i) for i in range(n))
    assert determines(range(n)) and determines(keep)
    minimal = {S for S in subsets(n) if determines(S)
               and all(not determines(tuple(j for j in S if j != i)) for i in S)}
    assert minimal == {tuple(S) for S in d["minimal"]}
    assert keep in minimal and len(keep) == len(d["rivals"])
    for i, v in zip(keep, d["rivals"]):
        v = tuple(v)
        assert v != target and not fits(v,i)
        assert all(fits(v,j) for j in keep if j != i)
    print(d["id"], "minimal:", sorted(minimal), "rivals verified:", len(keep))

def uniform_checks():
    for case, f in [(5,"Bilinear"),(6,"Bilinear"),(13,"Bilinear"),
                    (7,"Circle"),(8,"Circle"),(14,"Circle"),
                    (9,"Conic"),(10,"Conic"),(15,"Conic")]:
        H = [(x,y) for x in I for y in I if x <= y and hit(case-1,x,y)]
        R = [row(f,["hit",x,y])[0] for x,y in H]
        for k in range(1,min(len(R),len(R[0]))+1):
            assert all(rank(S) == k for S in combinations(R,k)), case
    assert [(x,y) for x in I for y in I if 2*(x*x+y*y)+x+y == 0] == [(0,0)]

def fmt_set(S):
    return "".join(L[i] for i in S)

def fmt_target(d, t):
    return f"{t[0]} {t[1]}" if d["family"] == "deck" else "$("+",".join(map(str,t))+")$"

def fmt_clue(c):
    if c[0] == "structural":
        return "Polynomial has $b=0$"
    return f"{c[0].title()} $({c[1]},{c[2]})$"

def render():
    out = [r"% Generated from rival-dossiers.json. Keep the key separate.",
           r"\section{Printable dossiers}\label{dossiers}",
           "Cut on the horizontal lines. Give only these pages to players.", ""]
    for i,d in enumerate(DOSSIERS):
        if i and i % 2 == 0:
            out.append(r"\clearpage")
        out += [r"\noindent\begin{minipage}[t][3.12in][t]{\linewidth}",
                r"{\large\bfseries "+d["id"]+" --- "+d["title"]+r"}\par",
                r"\textbf{Model:} "+("All 36 beginner cards." if d["family"]=="deck"
                                      else d["family"]+" over real coefficients.")+r"\par"]
        out += [L[j]+". "+fmt_clue(c)+r"\par" for j,c in enumerate(d["clues"])]
        out += [r"\smallskip",r"Keep: \hrulefill\par",r"Target: \hrulefill\par",
                "Rival for each kept clue: use the ledger.",""]
        if "false_basis" in d:
            out.append(r"Challenge: explain why ABC is a false basis.\par")
        out.append(r"\end{minipage}\par\hrule")
    out += [r"\clearpage",r"\section{Answer key (keep private)}\label{key}",
            "For algebra cards the tuples are in the coefficient order on the family sheet.",
            r"A rival fits the other \emph{kept} clues but violates the named one. It need not fit discarded clues.",""]
    for d in DOSSIERS:
        out += [r"\subsection*{"+d["id"]+" --- "+d["title"]+"}",
                "Target: "+fmt_target(d,d["target"])+". All minimal determining sets: "+
                ", ".join(map(fmt_set,d["minimal"]))+".",""]
        if "circuits" in d:
            out += ["Circuits among printed rows: "+(", ".join(map(fmt_set,d["circuits"])) or "none")+".",""]
        out += [r"\begin{center}\begin{tabular}{ll}\toprule",
                "Remove from "+fmt_set(d["keep"])+r"& Rival\\\midrule",""]
        out += [L[i]+" & "+fmt_target(d,v)+r"\\" for i,v in zip(d["keep"],d["rivals"])]
        out += [r"\bottomrule\end{tabular}\end{center}"]
        if d["id"]=="A4":
            out.append("ABC has common sum four and rank two, so it is not a basis. ABD has two different products at sum four and another sum.")
        if d["id"]=="A5":
            out.append("Every triple is independent: each vertical line contains exactly two points.")
    return "\n".join(out)+"\n"

if __name__ == "__main__":
    for d in DOSSIERS:
        check(d)
    uniform_checks()
    print("All eight dossiers and nine numbered-case uniformity tests passed.")
    target = ROOT/"rival-dossiers.tex"
    if "--generate" in argv:
        target.write_text(render(), encoding="utf8")
    if "--check" in argv:
        def nonblank(s):
            return [line.strip() for line in s.splitlines() if line.strip()]
        assert nonblank(target.read_text(encoding="utf8")) == nonblank(render())
        print("Printable dossiers match the audited data.")
