from fractions import Fraction
import random
import streamlit as st
import sarvam_client as api

skills = [
    "Both sides",
    "Brackets",
    "Fractions",
    "School trip",
    "Discount and tax",
    "Rectangle",
]


def problem(level, x, b):
    # Each checkpoint has one exact numeric target and a worked explanation.
    if level == 0:
        c = 3 * x + b
        return f"5x − {b} = 2x + {c}", [
            (
                "Subtract 2x from both sides. What coefficient of x remains on the left?",
                3,
                "Combine like terms. 5x − 2x = 3x.",
            ),
            (
                "Add the constant back to both sides. What does 3x equal?",
                c + b,
                f"3x = {c} + {b} = {c+b}.",
            ),
            ("Solve for x.", x, f"Divide both sides by 3. x = {x}."),
        ]
    if level == 1:
        c = 2 * x - 3 * b
        return f"3(x − {b}) = x + {c}", [
            (
                "Expand the left side. What is the signed constant term?",
                -3 * b,
                f"Multiply both terms by 3. The constant is −3 × {b} = {-3*b}.",
            ),
            (
                "Subtract x and move the constant across. What does 2x equal?",
                2 * x,
                f"2x = {c} + {3*b} = {2*x}.",
            ),
            ("Find x.", x, f"Divide {2*x} by 2 to get {x}."),
        ]
    if level == 2:
        c = 2 * x - 3 * b
        return f"(x − {b})/4 = (x + {c})/12", [
            (
                f"Multiply both sides by 12. What multiplier remains outside (x − {b}) on the left?",
                3,
                "12 divided by 4 leaves 3. The right denominator cancels.",
            ),
            (
                "Expand and collect terms. What does 2x equal?",
                2 * x,
                f"3x − {3*b} = x + {c}, so 2x = {c+3*b}.",
            ),
            (
                "Find x and check both sides.",
                x,
                f"x = {x}. Both sides equal {Fraction(x-b,4)}.",
            ),
        ]
    if level == 3:
        fee, rate = 50 * b, 10 * b
        return (
            f"A class pays ₹{fee} to book a bus plus ₹{rate} per student. Another bus charges ₹{rate+25} per student with no booking fee. When do the prices match?",
            [
                (
                    "How much more per student does the second bus charge?",
                    25,
                    f"Subtract the two rates. {rate+25} − {rate} = 25.",
                ),
                (
                    "How many students offset the booking fee?",
                    fee // 25,
                    f"Divide ₹{fee} by ₹25 per student to get {fee//25} students.",
                ),
                (
                    "What is the total fare in rupees for either bus then?",
                    (rate + 25) * 2 * b,
                    f"Multiply {2*b} by ₹{rate+25}. Both cost ₹{(rate+25)*2*b}.",
                ),
            ],
        )
    if level == 4:
        price = 100 * x
        return (
            f"A bicycle marked ₹{price} is discounted by 20%. The store then adds 5% tax on the reduced price. What will you pay?",
            [
                (
                    "What is the discounted price in rupees before tax?",
                    80 * x,
                    f"Keep 80% of ₹{price}, which gives ₹{80*x}.",
                ),
                (
                    "How many rupees of tax are added?",
                    4 * x,
                    f"Take 5% of ₹{80*x}, giving ₹{4*x}.",
                ),
                (
                    "What is the final price in rupees?",
                    84 * x,
                    f"Add ₹{4*x} to ₹{80*x} to get ₹{84*x}.",
                ),
            ],
        )
    p = 6 * x + 2 * b
    return (
        f"A rectangular garden has perimeter {p} m. Its length is {b} m more than twice its width. Find its area.",
        [
            (
                "What is the sum of length and width in metres?",
                p // 2,
                f"Each side appears twice. Divide {p} by 2 to get {p//2}.",
            ),
            (
                "Find the width in metres.",
                x,
                f"3w + {b} = {p//2}. Subtract {b} and divide by 3 to get {x}.",
            ),
            (
                "What is the area in square metres?",
                x * (2 * x + b),
                f"Length is {2*x+b} m. Multiply by {x} m to get {x*(2*x+b)} m².",
            ),
        ],
    )


hints = [
    [
        "Subtract coefficients, keeping x.",
        "Undo subtraction with addition.",
        "Divide by the coefficient.",
    ],
    [
        "Distribute the multiplier to the negative term too.",
        "Keep x terms together and numbers together.",
        "Halve the right side.",
    ],
    [
        "Divide the common denominator by the left denominator.",
        "Distribute before moving terms across.",
        "Divide by two, then substitute.",
    ],
    [
        "Compare the per-person rates only.",
        "Divide the fixed cost by the saving per student.",
        "Use the bus with no booking fee.",
    ],
    [
        "What percentage remains after the discount?",
        "Use the reduced price as the tax base.",
        "Tax increases the reduced price.",
    ],
    [
        "Perimeter counts each dimension twice.",
        "Write length as 2w plus the extra metres.",
        "Multiply length by width, using metres for both.",
    ],
]


def advice(exc):
    if isinstance(exc, PermissionError):
        return "Access denied. Check the replacement key and model access."
    if isinstance(exc, (TimeoutError, ConnectionError)):
        return "Network or timeout issue. Retry later."
    if "402" in str(exc):
        return "Check Sarvam billing and credits."
    if "rate limit" in str(exc):
        return "Rate limit reached. Wait before retrying."
    if "400" in str(exc) or "404" in str(exc):
        return "Check model availability and API version."
    return "No usable reply. Check Sarvam service status and account settings."


def fresh(level, last=None):
    x, b = random.randint(14, 32), random.randint(2, 8)
    if last and (b == last["b"] or x == last["x"]):
        b, x = 2 + (last["b"] - 1) % 7, 14 + (last["x"] - 13) % 19
    return dict(
        level=level,
        x=x,
        b=b,
        i=0,
        errors=0,
        tries=0,
        helped=False,
        notes={},
        revealed=[],
    )


def render():
    s = st.session_state
    st.title("Practice lab")
    st.caption("CLASS 8  /  Guided practice • Progress lasts for this session.")
    if "rounds" not in s:
        s.rounds = []
        s.task = fresh(2)
    t = s.task
    level = t["level"]
    with st.sidebar:
        pick = st.selectbox("Choose a skill", skills, index=2)
        if st.button("Start this skill"):
            s.task = fresh(skills.index(pick), t)
            st.rerun()
        if s.rounds:
            st.write("Completed this session")
            st.dataframe(s.rounds, hide_index=True)
    q, steps = problem(level, t["x"], t["b"])
    i = t["i"]
    st.subheader(skills[level])
    st.write(q)
    st.progress(i / 3, text=f"{i} of 3 steps complete")
    for n in range(i):
        st.write(("Worked example · " if n in t["revealed"] else "✓ ") + steps[n][2])
    if i == 3:
        assisted = t["errors"] > 0 or t["helped"]
        nxt = level if assisted else (level + 1) % len(skills)
        st.success(
            "Try a fresh version independently."
            if assisted
            else f"All three correct independently. Next up — {skills[nxt]}."
        )
        if st.button("Next problem"):
            s.task = fresh(nxt, t)
            st.rerun()
        return
    ask, target, solution = steps[i]
    with st.form(f"step_{level}_{t['x']}_{t['b']}_{i}", clear_on_submit=True):
        raw = st.text_input(
            ask, placeholder="Number only, e.g. −12 or 3/4", max_chars=18
        )
        submit = st.form_submit_button("Check step", type="primary")

    def advance():
        t["i"] += 1
        if t["i"] == 3:
            s.rounds.append(
                dict(skill=skills[level], errors=t["errors"], support=t["helped"])
            )
        t["tries"] = 0
        t["notes"] = {}
        st.rerun()

    if submit:
        try:
            v = raw.strip().replace("−", "-")
            if any(c not in "0123456789-+./" for c in v):
                raise ValueError
            value = Fraction(v)
        except (ValueError, ZeroDivisionError):
            st.info("Enter a number or fraction with a nonzero denominator.")
        else:
            if value == target:
                advance()
            t["errors"] += 1
            t["tries"] += 1
            t["feedback"] = "Check the sign." if value == -target else hints[level][i]
    if t["tries"]:
        st.warning(t["feedback"])
        if t["tries"] >= 2 and st.button("Work through this step"):
            t["helped"] = True
            t["revealed"].append(i)
            advance()
    if st.button("Give me a hint"):
        t["helped"] = True
        t["notes"]["local"] = hints[level][i]
    if "local" in t["notes"]:
        st.info(t["notes"]["local"])
    st.divider()
    if not api.get_api_key():
        st.caption(
            "Built-in coaching active. To add Sarvam, set SARVAM_API_KEY in Streamlit app settings → Secrets and restart."
        )
        return
    lang = st.radio("Sarvam hint language", ["English", "Hindi"], horizontal=True)
    if lang not in t["notes"] and st.button("Ask Sarvam for a hint"):
        prompt = f"Give one short Class 8 hint in {lang}. Do not solve or reveal answers. Problem: {q}. Current step: {ask}. Teaching cue: {hints[level][i]}"
        try:
            t["notes"][lang] = api.chat_completion([dict(role="user", content=prompt)])
            t["helped"] = True
        except Exception as exc:
            st.warning(advice(exc))
            t["helped"] = True
            t["notes"]["local"] = hints[level][i]
            st.info(hints[level][i])
    if lang in t["notes"]:
        st.caption("AI hint · Check against the worked steps")
        st.text(t["notes"][lang])
