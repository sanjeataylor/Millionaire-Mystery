
import random
import streamlit as st

st.set_page_config(
    page_title="Millionaire Mystery | The Investigation",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed"
)


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=DM+Sans:wght@400;500;600;700&display=swap');

:root {
    --background: #100e11;
    --panel: #19161b;
    --panel-light: #211c22;
    --gold: #c9a66b;
    --gold-light: #ead3a1;
    --burgundy: #762e3d;
    --text: #f2ece5;
    --muted: #aaa0a4;
    --border: #393037;
}

.stApp {
    background:
        radial-gradient(ellipse at 50% 0%, #30202a 0%, #100e11 55%);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Cormorant Garamond', Georgia, serif !important;
    color: var(--gold-light) !important;
    letter-spacing: 0.4px;
}

h1 {
    font-size: clamp(2.8rem, 6vw, 5rem) !important;
    line-height: 1 !important;
}

h2 {
    font-size: 2.1rem !important;
}

h3 {
    font-size: 1.55rem !important;
}

p, li, label, .stMarkdown {
    color: var(--text);
}

.hero {
    text-align: center;
    padding: 3rem 1rem 2.5rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2rem;
}

.eyebrow {
    color: var(--gold);
    text-transform: uppercase;
    letter-spacing: 4px;
    font-size: 0.72rem;
    font-weight: 700;
    margin-bottom: 1rem;
}

.hero-title {
    font-family: 'Cormorant Garamond', Georgia, serif;
    color: var(--gold-light);
    font-size: clamp(3rem, 8vw, 5.8rem);
    line-height: 0.98;
    font-weight: 600;
}

.hero-subtitle {
    color: var(--muted);
    font-size: 1rem;
    max-width: 620px;
    margin: 1.3rem auto 0;
    line-height: 1.8;
}

.gold-line {
    height: 1px;
    width: 90px;
    background: var(--gold);
    margin: 1.5rem auto;
}

.panel {
    background: linear-gradient(145deg, #211c22, #171419);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.4rem;
    margin-bottom: 1rem;
}

.case-kicker {
    color: var(--gold);
    text-transform: uppercase;
    letter-spacing: 2px;
    font-size: 0.7rem;
    font-weight: 700;
    margin-bottom: 0.6rem;
}

.case-title {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: clamp(2.4rem, 5vw, 3.7rem);
    line-height: 1.05;
    color: var(--gold-light);
    margin: 0.2rem 0 1rem;
}

.case-story {
    color: #ded4d6;
    font-size: 1rem;
    line-height: 1.9;
}

.suspect-card {
    background: #1b171c;
    border: 1px solid #393037;
    border-left: 3px solid var(--burgundy);
    border-radius: 8px;
    padding: 1rem 1.1rem;
    margin: 0.6rem 0;
}

.suspect-name {
    color: var(--gold-light);
    font-weight: 700;
    margin-bottom: 0.3rem;
}

.suspect-detail {
    color: #c5bbc0;
    font-size: 0.88rem;
    line-height: 1.7;
}

.timeline-row {
    border-left: 1px solid var(--gold);
    padding: 0.2rem 0 1rem 1rem;
    margin-left: 0.4rem;
}

.timeline-time {
    color: var(--gold);
    font-size: 0.77rem;
    font-weight: 700;
    letter-spacing: 1px;
}

.timeline-event {
    color: #ded4d6;
    font-size: 0.91rem;
    line-height: 1.7;
    margin-top: 0.2rem;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #d2b47b, #ae854b);
    color: #171116 !important;
    border: none;
    border-radius: 6px;
    min-height: 3rem;
    font-weight: 700;
    letter-spacing: 0.3px;
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #ead3a1;
    border: none;
    color: #171116 !important;
    transform: translateY(-1px);
}

.stTextInput input {
    background: #171419;
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 6px;
}

div[data-baseweb="radio"] label {
    background: #1b171c;
    border: 1px solid #393037;
    border-radius: 6px;
    padding: 0.5rem 0.7rem;
}

.stProgress > div > div > div > div {
    background: var(--gold);
}

div[data-testid="stMetric"] {
    background: #1b171c;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1rem;
}

div[data-testid="stMetricLabel"] {
    color: var(--muted);
}

div[data-testid="stMetricValue"] {
    color: var(--gold-light);
}


div[data-testid="stAlert"] {
    background: #c62828 !important;
    border: 1px solid #ff7777 !important;
    border-radius: 8px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p {
    color: #000000 !important;
}

div[data-testid="stAlert"] * {
    color: #000000 !important;
}


hr {
    border-color: var(--border);
}

.small-note {
    color: var(--muted);
    font-size: 0.8rem;
    line-height: 1.7;
}

.footer {
    text-align: center;
    border-top: 1px solid var(--border);
    margin-top: 3rem;
    padding-top: 1.5rem;
    color: var(--muted);
    font-size: 0.75rem;
    letter-spacing: 1px;
}

@media (max-width: 640px) {
    .block-container {
        padding: 1rem 1rem 3rem;
    }
    .hero {
        padding: 2rem 0.4rem;
    }
    .panel {
        padding: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)


CASES = [
    {
        "id": "MM-001",
        "title": "The Last Toast",
        "category": "MURDER INVESTIGATION",
        "location": "Blackwood Estate, English countryside",
        "date": "Friday, 13 November",
        "difficulty": "INTERMEDIATE",
        "victim": "Lord Sebastian Blackwood",
        "story": (
            "At 10:18 PM on Friday the 13th, Lord Sebastian Blackwood "
            "collapses during a private anniversary dinner at his estate. "
            "The guests initially believe he has suffered a medical emergency. "
            "However, the family physician discovers evidence suggesting "
            "that his drink was deliberately tampered with. The dining room "
            "doors were watched by two servants, and a storm has made the "
            "estate's security cameras unreliable. The detective must "
            "reconstruct the final forty minutes of the dinner."
        ),
        "victim_detail": (
            "Sebastian, 62, owned a chain of luxury hotels. Earlier that "
            "evening, he announced that he planned to change his will. "
            "He intended to remove one family member from the inheritance."
        ),
        "suspects": [
            {
                "name": "Evelyn Blackwood",
                "role": "The Wife",
                "description": (
                    "Sebastian's wife of twenty-five years. She stood to "
                    "lose the estate if the new will excluded her. She says "
                    "she remained seated beside the fireplace from 9:45 PM "
                    "until the collapse."
                )
            },
            {
                "name": "Oliver Blackwood",
                "role": "The Heir",
                "description": (
                    "Sebastian's only son, whose debts had become a family "
                    "scandal. He admits arguing with his father at 9:40 PM. "
                    "He claims he was in the billiard room from 9:50 PM "
                    "onward, alone."
                )
            },
            {
                "name": "Dr. Helena Ward",
                "role": "The Physician",
                "description": (
                    "The family doctor who had treated Sebastian for years. "
                    "She had access to his medical records and medication. "
                    "She says she was in the entrance hall on a telephone "
                    "call from 10:00 PM to 10:12 PM."
                )
            },
            {
                "name": "Marcus Vale",
                "role": "The Business Partner",
                "description": (
                    "Sebastian's business partner, who feared being removed "
                    "from their hotel company. He claims he was in the study "
                    "reviewing financial documents from 9:55 PM to 10:10 PM."
                )
            }
        ],
        "timeline": [
            ("9:35 PM", "Dinner begins. All four suspects are present."),
            ("9:40 PM", "Oliver argues with Sebastian about his debts."),
            ("9:48 PM", "A servant pours fresh drinks. Sebastian's glass is marked with a silver star."),
            ("9:52 PM", "Evelyn leaves the table briefly to answer a call in the sitting room."),
            ("9:57 PM", "The dining room camera loses its signal during a power fluctuation."),
            ("10:02 PM", "A servant sees Marcus leaving the study corridor and walking toward the dining room."),
            ("10:06 PM", "Dr. Ward's telephone call ends. The call record confirms the end time, not her location."),
            ("10:11 PM", "Sebastian raises his glass for a toast."),
            ("10:18 PM", "Sebastian collapses. The doctor suspects deliberate poisoning.")
        ],
        "evidence": [
            "A laboratory test finds the same unusual chemical residue on the rim of Sebastian's glass and on a small dropper recovered from the study wastebasket.",
            "The dropper carries Marcus's fingerprints. He says he used it earlier that evening to apply ink to a damaged fountain pen.",
            "The study's wastebasket was emptied at 9:30 PM. The dropper was found beneath fresh paper scraps added after that time.",
            "A servant confirms that Sebastian's marked glass was placed on the table at 9:48 PM and was not switched afterward.",
            "The financial documents in the study contain a draft notice ending Marcus's role in the hotel company, dated that afternoon."
        ],
        "question": "Who is the strongest suspect based on the evidence?",
        "options": [
            "Evelyn Blackwood",
            "Oliver Blackwood",
            "Dr. Helena Ward",
            "Marcus Vale"
        ],
        "answer": "Marcus Vale",
        "explanation": (
            "Marcus had a clear financial motive: Sebastian intended to end "
            "his role in the company. The dropper containing matching chemical "
            "residue was found in the study, and Marcus's fingerprints connect "
            "him to it. His claim that he was reviewing documents is also "
            "weakened by the servant who saw him leave the study corridor. "
            "These clues make Marcus the strongest suspect, although the "
            "evidence does not establish every step of the crime."
        ),
        "hint": (
            "Look beyond who argued with Sebastian. Which suspect has both "
            "a specific financial motive and a physical connection to the "
            "chemical residue?"
        )
    },
    {
        "id": "MM-002",
        "title": "The Vanishing Fortune",
        "category": "FINANCIAL CONSPIRACY",
        "location": "The penthouse offices of Sterling House",
        "date": "Monday, 2 February",
        "difficulty": "INTERMEDIATE",
        "victim": "The Sterling Foundation",
        "story": (
            "At 8:30 AM on Monday, the Sterling Foundation discovers that "
            "$4.8 million has been transferred out of its investment account. "
            "The money was meant to fund a children's hospital wing, and "
            "the transfer was approved using credentials belonging to the "
            "foundation's executive director. Four senior employees had "
            "access to the relevant office systems. Each gives a different "
            "account of their movements during the previous evening."
        ),
        "victim_detail": (
            "The foundation is controlled by the wealthy Sterling family. "
            "A public announcement about the missing money would destroy "
            "the reputation of its new charitable initiative."
        ),
        "suspects": [
            {
                "name": "Nadia Sterling",
                "role": "Executive Director",
                "description": (
                    "The founder's daughter. She had authority to approve "
                    "transfers but insists she logged out at 6:00 PM. "
                    "She says she attended a charity reception afterward."
                )
            },
            {
                "name": "Graham Pike",
                "role": "Chief Financial Officer",
                "description": (
                    "Responsible for financial reporting. He says he left "
                    "at 7:00 PM and went directly home. He had recently "
                    "disagreed with Nadia about the foundation's budget."
                )
            },
            {
                "name": "Tessa Morgan",
                "role": "Systems Administrator",
                "description": (
                    "Maintains the foundation's computer systems. She says "
                    "she was remotely fixing a printer problem between "
                    "7:30 PM and 8:15 PM, using her own administrator account."
                )
            },
            {
                "name": "Victor Chen",
                "role": "Investment Adviser",
                "description": (
                    "Managed the foundation's investment portfolio. He says "
                    "he was on a video call with overseas clients from "
                    "7:45 PM to 8:30 PM."
                )
            }
        ],
        "timeline": [
            ("6:00 PM", "Nadia says she logs out of her executive account."),
            ("6:42 PM", "Building records show Graham exits the lobby."),
            ("7:18 PM", "A transfer request is created but remains pending."),
            ("7:32 PM", "Tessa opens a remote support session for a printer issue."),
            ("7:46 PM", "Victor's scheduled client call begins."),
            ("8:04 PM", "The $4.8 million transfer is approved using Nadia's executive credentials."),
            ("8:11 PM", "The funds are sent to a newly created external account."),
            ("8:20 PM", "Tessa's remote support session ends."),
            ("8:30 AM", "The foundation's bank flags the transfer for review.")
        ],
        "evidence": [
            "The approval log confirms Nadia's credentials were used at 8:04 PM, but it does not prove Nadia personally used them.",
            "A security report shows the approval originated from a workstation inside the executive office.",
            "Tessa's remote session was connected to the printer workstation, not the executive workstation.",
            "Graham's building exit record places him outside the office before the transfer was approved.",
            "The executive workstation's access log records a local keyboard session beginning at 7:58 PM. The badge reader shows Nadia's office badge was used at 7:55 PM."
        ],
        "question": "Whose movements are most directly connected to the suspicious approval?",
        "options": [
            "Nadia Sterling",
            "Graham Pike",
            "Tessa Morgan",
            "Victor Chen"
        ],
        "answer": "Nadia Sterling",
        "explanation": (
            "The strongest evidence points to Nadia: her badge was used at "
            "7:55 PM, followed by a local session on the executive workstation "
            "and approval using her credentials. This is stronger than the "
            "credential record alone. The evidence suggests she was connected "
            "to the approval, though a badge could theoretically be borrowed."
        ),
        "hint": (
            "Credentials can be stolen. Look for evidence connecting a person "
            "to the physical workstation shortly before the transfer."
        )
    },
    {
        "id": "MM-003",
        "title": "An Heir in Disguise",
        "category": "SECRET IDENTITY",
        "location": "The Marlowe Hotel, New York",
        "date": "Saturday, 21 June",
        "difficulty": "CHALLENGING",
        "victim": "The Marlowe Family Trust",
        "story": (
            "At an exclusive charity gala, a stranger introduces himself as "
            "Adrian Marlowe, the long-lost grandson of the late hotel magnate. "
            "He claims that the family concealed his identity to prevent him "
            "from inheriting a fortune. By midnight, the family's lawyer "
            "discovers that someone has removed the original trust document "
            "from a locked presentation case. Three guests had an opportunity "
            "to enter the private archive during the reception."
        ),
        "victim_detail": (
            "The trust controls a hotel empire worth hundreds of millions. "
            "A genuine grandson could have a legal claim to a substantial share."
        ),
        "suspects": [
            {
                "name": "Adrian Marlowe",
                "role": "The Mysterious Guest",
                "description": (
                    "Claims to be the missing grandson. He arrived with no "
                    "family invitation and says he wants only the truth. "
                    "He was seen near the archive shortly before the document vanished."
                )
            },
            {
                "name": "Celeste Marlowe",
                "role": "The Current Heiress",
                "description": (
                    "The late magnate's granddaughter and current beneficiary. "
                    "She says she was giving a speech in the ballroom when "
                    "the document disappeared."
                )
            },
            {
                "name": "Richard Sloane",
                "role": "The Family Lawyer",
                "description": (
                    "Custodian of the trust documents. He says he locked the "
                    "archive at 9:15 PM and kept the key in his inside jacket pocket."
                )
            },
            {
                "name": "Mina Brooks",
                "role": "The Event Planner",
                "description": (
                    "Organized the gala and held a temporary service pass. "
                    "She says she was backstage coordinating the caterers "
                    "between 9:20 PM and 9:45 PM."
                )
            }
        ],
        "timeline": [
            ("9:10 PM", "Richard places the original trust document in the archive case."),
            ("9:15 PM", "Richard says he locks the archive."),
            ("9:22 PM", "Adrian is seen in the corridor outside the archive."),
            ("9:28 PM", "Celeste begins her scheduled ballroom speech."),
            ("9:31 PM", "The archive door opens using Richard's key."),
            ("9:36 PM", "Mina's service pass is recorded at the kitchen entrance, not the archive."),
            ("9:40 PM", "Celeste's speech is still being recorded on the ballroom stage."),
            ("9:43 PM", "Adrian leaves the archive corridor carrying a folded event program."),
            ("10:02 PM", "Richard discovers the trust document is missing.")
        ],
        "evidence": [
            "The archive lock shows no signs of forced entry.",
            "Richard's key was used at 9:31 PM. He says it never left his possession, but nobody independently confirms this.",
            "A camera shows Adrian near the archive before and after the recorded opening, but does not show him entering.",
            "Celeste's speech recording confirms she was on stage during the central part of the incident.",
            "A torn corner of the missing document is found inside the folded event program Adrian carried. The paper matches the missing document's unusual blue watermark."
        ],
        "question": "Who is most strongly linked to the missing trust document?",
        "options": [
            "Adrian Marlowe",
            "Celeste Marlowe",
            "Richard Sloane",
            "Mina Brooks"
        ],
        "answer": "Adrian Marlowe",
        "explanation": (
            "The torn piece of paper with the matching blue watermark was "
            "inside Adrian's program. He was also near the archive at the "
            "relevant time. The evidence strongly links him to the missing "
            "document, although the case does not conclusively prove how "
            "he obtained Richard's key."
        ),
        "hint": (
            "The archive access log narrows the time window. Which suspect "
            "has physical evidence connected to the missing document?"
        )
    }
]


def start_game(name, mode):
    st.session_state.player_name = name
    st.session_state.mode = mode
    st.session_state.case_order = list(range(len(CASES)))
    random.shuffle(st.session_state.case_order)
    st.session_state.position = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.finished = False
    st.session_state.started = True
    st.session_state.hint_used = False


def next_case():
    st.session_state.position += 1
    st.session_state.answered = False
    st.session_state.hint_used = False

    if st.session_state.position >= len(CASES):
        if st.session_state.mode == "Endless Mode":
            random.shuffle(st.session_state.case_order)
            st.session_state.position = 0
        else:
            st.session_state.finished = True


def reset_game():
    st.session_state.started = False
    st.session_state.answered = False
    st.session_state.finished = False
    st.session_state.hint_used = False


def show_hero():
    st.markdown("""
    <div class="hero">
        <div class="eyebrow">Private Investigations · Made by S.Taylor</div>
        <div class="hero-title">MILLIONAIRE<br>MYSTERY</div>
        <div class="gold-line"></div>
        <div class="hero-subtitle">
            Behind every fortune lies a secret. Behind every secret,
            someone willing to protect it at any cost.
            The truth is waiting to be uncovered.
        </div>
    </div>
    """, unsafe_allow_html=True)


def show_suspects(suspects):
    for suspect in suspects:
        st.markdown(
            f"""
            <div class="suspect-card">
                <div class="suspect-name">
                    {suspect['name']} · {suspect['role']}
                </div>
                <div class="suspect-detail">
                    {suspect['description']}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


def show_timeline(timeline):
    for time, event in timeline:
        st.markdown(
            f"""
            <div class="timeline-row">
                <div class="timeline-time">{time}</div>
                <div class="timeline-event">{event}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


defaults = {
    "started": False,
    "answered": False,
    "finished": False,
    "hint_used": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


show_hero()

if not st.session_state.started:

    st.markdown(
        '<div class="eyebrow">Your investigation begins here</div>',
        unsafe_allow_html=True
    )
    st.header("Enter the world of secrets.")

    left, right = st.columns([1.15, 0.85], gap="large")

    with left:
        st.markdown("""
        <div class="panel">
            <h3>Two ways to investigate.</h3>
            <p>
                <b>Level Mode</b><br>
                Solve each case in your investigation file.
                Read the evidence carefully and build your score.
            </p>
            <hr>
            <p>
                <b>Endless Mode</b><br>
                Continue solving mysteries for as long as you like.
                Every correct answer earns points.
            </p>
            <p class="small-note">
                Each correct answer earns 100 points.
                Hints are available if you need a little help.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)

        with st.form("start_form"):
            player_name = st.text_input(
                "DETECTIVE NAME",
                placeholder="Enter your name"
            )

            mode = st.radio(
                "CHOOSE YOUR INVESTIGATION",
                ["Level Mode", "Endless Mode"]
            )

            begin = st.form_submit_button(
                "OPEN CASE FILE",
                use_container_width=True
            )

        st.markdown('</div>', unsafe_allow_html=True)

        if begin:
            if player_name.strip():
                start_game(player_name.strip(), mode)
                st.rerun()
            else:
                st.warning("Enter your detective name to continue.")

    st.markdown("""
    <div class="footer">
        CONFIDENTIAL · AUTHORIZED INVESTIGATORS ONLY
    </div>
    """, unsafe_allow_html=True)


elif st.session_state.finished:

    st.markdown(
        '<div class="eyebrow">Investigation report · Final results</div>',
        unsafe_allow_html=True
    )
    st.title("The case files are closed.")

    st.markdown(
        f"Congratulations, **{st.session_state.player_name}**. "
        "Your investigation has concluded."
    )

    a, b = st.columns(2)

    with a:
        st.metric("FINAL SCORE", f"{st.session_state.score:,}")

    with b:
        st.metric("CASES COMPLETED", len(CASES))

    st.markdown("""
    <div class="panel">
        <h3>Every secret leaves a trace.</h3>
        <p>
            You have completed this investigation. A sharper eye,
            a stronger theory, and one more mystery solved.
        </p>
        <p class="small-note">
            Your score currently belongs to this game session.
            Permanent high scores can be added in a future version.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("BEGIN A NEW INVESTIGATION", use_container_width=True):
        reset_game()
        st.rerun()


else:

    position = st.session_state.position
    case_index = st.session_state.case_order[position]
    case = CASES[case_index]

    st.markdown(
        f'<div class="eyebrow">{case["id"]} · CONFIDENTIAL CASE FILE</div>',
        unsafe_allow_html=True
    )

    st.markdown(f'<div class="case-title">{case["title"]}</div>',
                unsafe_allow_html=True)

    st.markdown(
        f'<div class="case-kicker">{case["category"]} · '
        f'{case["difficulty"]}</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("CURRENT SCORE", f"{st.session_state.score:,}")

    with col2:
        if st.session_state.mode == "Level Mode":
            st.metric("CASE NUMBER", f"{position + 1} / {len(CASES)}")
        else:
            st.metric("ENDLESS ROUND", position + 1)

    with col3:
        st.metric("REWARD PER CASE", "100 PTS")

    if st.session_state.mode == "Level Mode":
        st.progress((position + 1) / len(CASES))

    st.markdown("---")

    story_left, story_right = st.columns([1.55, 1], gap="large")

    with story_left:
        st.markdown('<div class="eyebrow">01 · The incident</div>',
                    unsafe_allow_html=True)
        st.markdown(f"### {case['location']}")
        st.caption(f"{case['date']} · Subject: {case['victim']}")
        st.markdown(
            f'<div class="case-story">{case["story"]}</div>',
            unsafe_allow_html=True
        )

        st.markdown("#### The victim / case background")
        st.write(case["victim_detail"])

    with story_right:
        st.markdown('<div class="eyebrow">02 · Investigator briefing</div>',
                    unsafe_allow_html=True)

        st.markdown("""
        <div class="panel">
            <h3>Your objective</h3>
            <p>
                Examine the timeline. Compare each suspect's statement
                with the evidence. Look for contradictions, motives,
                and opportunities.
            </p>
            <p class="small-note">
                A motive is not proof. A suspicious statement is not
                proof either. Build your conclusion from the evidence.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="eyebrow">03 · Persons of interest</div>',
                unsafe_allow_html=True)
    st.header("Meet the suspects")

    show_suspects(case["suspects"])

    st.markdown("---")
    st.markdown('<div class="eyebrow">04 · Reconstruct the events</div>',
                unsafe_allow_html=True)
    st.header("The timeline")

    show_timeline(case["timeline"])

    st.markdown("---")
    st.markdown('<div class="eyebrow">05 · Evidence locker</div>',
                unsafe_allow_html=True)
    st.header("Evidence collected")

    for number, evidence in enumerate(case["evidence"], start=1):
        with st.expander(f"Evidence {number:02d}"):
            st.write(evidence)

    st.markdown("---")
    st.markdown('<div class="eyebrow">06 · Your conclusion</div>',
                unsafe_allow_html=True)
    st.header("Who is responsible?")

    st.write(
        "Review the case before making your decision. "
        "Once submitted, your answer will be locked for this round."
    )

    if not st.session_state.answered:

        with st.form(f"answer_form_{position}"):
            chosen_suspect = st.radio(
                case["question"],
                case["options"]
            )

            submitted = st.form_submit_button(
                "SUBMIT YOUR CONCLUSION",
                use_container_width=True
            )

        hint_col, empty_col = st.columns([1, 2])

        with hint_col:
            if st.button("REQUEST A HINT", use_container_width=True):
                st.session_state.hint_used = True

        if st.session_state.hint_used:
            st.info(case["hint"])

        if submitted:
            st.session_state.chosen_suspect = chosen_suspect
            st.session_state.answered = True

            if chosen_suspect == case["answer"]:
                st.session_state.score += 100

            st.rerun()

    else:

        if st.session_state.chosen_suspect == case["answer"]:
            st.success("CORRECT CONCLUSION · 100 POINTS AWARDED")
        else:
            st.error(
                f"INCORRECT CONCLUSION · The strongest suspect is "
                f"{case['answer']}."
            )

        st.markdown("### The detective's explanation")
        st.write(case["explanation"])

        st.markdown(
            f'<div class="panel"><div class="case-kicker">'
            f'CASE {case["id"]} · FINDINGS</div>'
            f'<p>{case["explanation"]}</p></div>',
            unsafe_allow_html=True
        )

        if st.button("CONTINUE INVESTIGATION →", use_container_width=True):
            next_case()
            st.rerun()

st.markdown("""
<div class="footer">
    MILLIONAIRE MYSTERY · EVERY FORTUNE HAS A SECRET
</div>
""", unsafe_allow_html=True)



