import re
import streamlit as st

REQUIRED = {"JavaScript": r"javascript|\bjs\b", "HTML": r"html", "CSS": r"\bcss",
            "React": r"\breact", "Git": r"\bgit(hub)?\b"}
NICE = {"Node.js": r"\bnode(\.?js)?\b", "SQL": r"\b(my)?sql\b", "Python": r"python"}

CVS = [
    "JavaScript, HTML, CSS, React, Git, Node.js, SQL, Python",
    "JavaScript, HTML, CSS, React, Git, Node", "JS, HTML, CSS, React, GitHub, MySQL",
    "JavaScript, HTML, CSS, React", "HTML, CSS, JavaScript, Git", "Python, SQL, Git",
    "Java, Spring, SQL", "HTML and CSS portfolio sites", "React and JavaScript apps, GitHub",
    "Node.js APIs, JavaScript, SQL, Git", "Python, machine learning", "Graphic design, Figma",
    "HTML, CSS, Python", "JavaScript games, HTML, Git", "ReactJS, CSS, HTML",
    "C++, data structures, Git", "SQL reports, Excel", "NodeJS, React, JS",
    "Manual testing, HTML", "Sales and customer support",
]

def check(text):
    has = lambda p: re.search(p, text, re.IGNORECASE) is not None
    found = [k for k, p in REQUIRED.items() if has(p)]
    missing = [k for k in REQUIRED if k not in found]
    extra = [k for k, p in NICE.items() if has(p)]
    score = round((len(found) * 2 + len(extra)) / 13 * 100)
    return score, found, missing, extra

st.title("Resume Screener")
st.write("Role: Junior web developer. Required: JavaScript, HTML, CSS, React, Git. "
         "Good to have: Node.js, SQL, Python.")

resume = st.text_area("Paste resume text",
    "Built two college projects using JavaScript, React, HTML and CSS. Uses GitHub daily. Basic SQL.")

if st.button("Check match"):
    score, found, missing, extra = check(resume)
    st.metric("Match score", f"{score}%")
    st.write("**Required, found:**", ", ".join(found) or "none")
    st.write("**Required, missing:**", ", ".join(missing) or "none")
    st.write("**Good to have, found:**", ", ".join(extra) or "none")
    if score >= 70:
        st.success("Review for interview")
    elif score >= 40:
        st.warning("Review manually")
    else:
        st.info("Low match, still check by hand")

st.header("Consistency tests")
tests = {
    "Same input twice": lambda s: s,
    "Capital letters": str.upper,
    "Reordered skills": lambda s: ", ".join(reversed(s.split(", "))),
    "Added name and city": lambda s: "Candidate A, Pune. " + s,
}
for name, change in tests.items():
    same = sum(check(change(s))[0] == check(s)[0] for s in CVS)
    st.write(f"{name}: {same} of {len(CVS)} scores unchanged")

st.header("Ranking of 20 synthetic resumes")
rows = [{"Resume": f"R{i}", "Skills": s, "Score (%)": check(s)[0]}
        for i, s in enumerate(CVS, 1)]
st.table(sorted(rows, key=lambda r: r["Score (%)"], reverse=True))