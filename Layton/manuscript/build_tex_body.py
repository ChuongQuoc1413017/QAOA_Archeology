import json, re, subprocess
s=open("07_draft_v2.md").read()
body=s.split("## 1 Introduction",1)[1].split("## Declarations",1)[0]
body="## 1 Introduction"+body
body=body.rstrip().rstrip("-").rstrip()
def cut(text, start, end_pred, ph):
    i=text.index(start)
    lines=text[i:].split("\n")
    n=end_pred(lines)
    return text[:i]+ph+"\n"+"\n".join(lines[n:])
# Table 1: caption line(s) + blank + table until blank
def upto_table_end(lines):
    k=0; seen=False
    while k<len(lines):
        if lines[k].startswith("|"): seen=True
        elif seen and lines[k].strip()=="" : return k
        k+=1
    return k
body=cut(body,"**Table 1.**",upto_table_end,"TABLEONE")
body=cut(body,"**Table 2.**",upto_table_end,"TABLETWO")
def upto_blank_after_block(lines):  # paragraph + following bullet list
    k=1
    while k<len(lines) and not (lines[k].strip()=="" and (k+1>=len(lines) or not lines[k+1].startswith("-"))): k+=1
    return k
body=cut(body,"**Figure 1.**",upto_blank_after_block,"FIGONE")
def upto_blank(lines):
    k=0
    while k<len(lines) and lines[k].strip()!="": k+=1
    return k
body=cut(body,"**Figure 2.**",upto_blank,"FIGTWO")
body=cut(body,"**Figure 3.**",upto_blank,"FIGTHREE")
body=cut(body,"> **Box 1.",upto_blank,"BOXONE")
# citations
labels=json.load(open("labels.json"))
body=body.replace("(Scott 2000, 2002)","(\\citealp{scott2000,scott2002})")
body=body.replace("Nelson's (1916)","\\citeauthor{nelson1916}'s (\\citeyear{nelson1916})")
for k,lab in sorted(labels,key=lambda x:-len(x[1])):
    name,yr=lab.rsplit(" ",1)
    sp=lambda t: re.escape(t).replace("\\ ",r"\s+")
    body=re.sub(sp(name)+r"\s+\("+yr+r"\)",lambda m:f"\\citet{{{k}}}",body)
    body=re.sub(sp(lab),lambda m:f"\\citealp{{{k}}}",body)
left=re.findall(r"[A-Z][\w\-ıčüß']+(?: et al\.| and [A-Z]\w+)? \(?(?:1[89]|20)\d\d",body)
print("possible uncited:",left)
open("_body.md","w").write(body)
tex=subprocess.run(["pandoc","_body.md","-f","markdown-auto_identifiers+raw_tex+lists_without_preceding_blankline","-t","latex","--wrap=preserve","--shift-heading-level-by=-1"],capture_output=True,text=True,check=True).stdout
# headings: pandoc gives \section{1 Introduction}; strip leading numbers
tex=re.sub(r"\\(sub)*section\{\d+(?:\.\d+)* ",lambda m:m.group(0).split("{")[0]+"{",tex)
tex=tex.replace("\\tightlist\n","")
# unicode -> latex
sup=dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ⁺","0123456789-n+")); sub=dict(zip("₀₁₂₃₄₅₆₇₈₉ₓ","0123456789x"))
tex=re.sub("["+"".join(sup)+"]+",lambda m:"\\textsuperscript{"+"".join(sup[c] for c in m.group(0))+"}" if False else "$^{"+"".join(sup[c] for c in m.group(0))+"}$",tex)
tex=re.sub("["+"".join(sub)+"]+",lambda m:"$_{"+"".join(sub[c] for c in m.group(0))+"}$",tex)
rep={"τ_b":"$\\tau_b$","\\textbar τ\\_b\\textbar":"$|\\tau_b|$","√(n!/2)":"$\\sqrt{n!/2}$","√(n!)":"$\\sqrt{n!}$","×":"$\\times$","≈":"$\\approx$","≤":"$\\le$","≥":"$\\ge$","µ":"\\textmu{}","Å":"\\AA{}","π":"$\\pi$","→":"$\\rightarrow$","−":"$-$","…":"\\ldots{}","τ":"$\\tau$"}
for a,b in rep.items(): tex=tex.replace(a,b)
tex=tex.replace("$$","")  # merge adjacent math e.g. $^{2}$$^{-}$
open("overleaf/_body.tex","w").write(tex)
na=sorted(set(c for c in tex if ord(c)>127))
print("non-ascii left:",na)
