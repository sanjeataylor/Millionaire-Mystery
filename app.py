import random
import streamlit as st

st.set_page_config(
    page_title="Millionaire Mystery",
    page_icon="🔎"
)

CASES = [
    {
        "title": "The Stolen Sapphire",
        "type": "Stolen Fortune",
        "story": "A priceless sapphire disappears during a private dinner "
                 "at the Ashford estate. Four guests were inside the mansion.",
        "clues": [
            "The sapphire was last seen at 8:00 PM.",
            "Julian claimed he had left the mansion.",
            "A camera recorded Julian returning at 8:15 PM.",
            "The sapphire was discovered missing shortly after his return."
        ],
        "suspects": [
            "Julian Ashford", "Clara Bennett",
            "Marcus Cole", "Vivian Blake"
        ],
        "answer": "Julian Ashford",
        "explanation": "Julian's statement conflicts with the camera footage. "
                       "The evidence makes him the strongest suspect."
    },
    {
        "title": "Murder at Bellamy Manor",
        "type": "Murder Mystery",
        "story": "Business tycoon Richard Bellamy is found dead in his study "
                 "during a storm. The detective discovers suspicious evidence.",
        "clues": [
            "The study window was locked from the inside.",
            "Fresh garden mud was found on the study carpet.",
            "Victor claimed he stayed in the drawing room all evening.",
            "Victor's muddy shoes were found near the garden door."
        ],
        "suspects": [
            "Victor Bellamy", "Clara Bellamy",
            "Helen Moore", "Daniel Price"
        ],
        "answer": "Victor Bellamy",
        "explanation": "The mud and Victor's shoes contradict his account "
                       "of where he spent the evening."
    },
    {
        "title": "The Missing Will",
        "type": "Family Secrets",
        "story": "An inheritance will disappears the night before it is read. "
                 "The missing document could change who inherits the estate.",
        "clues": [
            "The will was last seen in the library desk.",
            "Marcus said he had not visited the library.",
            "A servant saw Marcus leaving the library near midnight.",
            "Marcus had argued about the inheritance."
        ],
        "suspects": [
            "Marcus Reed", "Olivia Reed",
            "James Carter", "Sophie Lane"
        ],
        "answer": "Marcus Reed",
        "explanation": "A witness placed Marcus in the library, contradicting "
                       "his statement. His argument provides a possible motive."
    },
    {
        "title": "The Silent Investor",
        "type": "Millionaire Mystery",
        "story": "Millions of dollars disappear from a luxury hotel company. "
                 "Only a few executives could approve large transfers.",
        "clues": [
            "The transfer required an executive account.",
            "Elena claimed she had not accessed the system.",
            "The system log recorded approval from Elena's account.",
            "No other executive account approved the transfer."
        ],
        "suspects": [
            "Elena Cross", "Peter Shaw",
            "Nina Wells", "Oliver Grant"
        ],
        "answer": "Elena Cross",
        "explanation": "The system log contradicts Elena's statement, "
                       "making her the strongest suspect based on the clues."
    },
    {
        "title": "Death at Midnight",
        "type": "Murder Mystery",
        "story": "Collector Adrian Frost dies after taking his usual evening "
                 "medication. The detective investigates who accessed it.",
        "clues": [
            "The medication was kept in a locked cabinet.",
            "Dr. Reed had the cabinet key that evening.",
            "Dr. Reed claimed the cabinet stayed locked all night.",
            "A witness saw Dr. Reed opening the cabinet before midnight."
        ],
        "suspects": [
            "Dr. Reed", "Lydia Frost",
            "Thomas Vale", "Eva Brooks"
        ],
        "answer": "Dr. Reed",
        "explanation": "A witness saw Dr. Reed open the cabinet, contradicting "
                       "the doctor's statement."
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


def next_case():
    st.session_state.position += 1
    st.session_state.answered = False

    if st.session_state.position >= len(CASES):
        if st.session_state.mode == "Endless Mode":
            random.shuffle(st.session_state.case_order)
            st.session_state.position = 0
        else:
            st.session_state.finished = True


if "started" not in st.session_state:
    st.session_state.started = False

if "answered" not in st.session_state:
    st.session_state.answered = False

if "finished" not in st.session_state:
    st.session_state.finished = False


st.title("🔎 Millionaire Mystery")
st.caption("Every fortune has a secret. Every clue tells a story.")
st.write("Solve crimes, uncover family secrets, and discover the truth.")

st.divider()


if not st.session_state.started:
    st.subheader("Welcome, Detective")

    with st.form("start_form"):
        name = st.text_input("Enter your detective name")
        mode = st.radio(
            "Choose a game mode",
            ["Level Mode", "Endless Mode"]
        )
        start_button = st.form_submit_button("Start Investigating")

    if start_button:
        if name.strip():
            start_game(name.strip(), mode)
            st.rerun()
        else:
            st.warning("Please enter your detective name.")


elif st.session_state.finished:
    st.subheader("🏆 Investigation Complete!")
    st.write(f"Well done, {st.session_state.player_name}!")
    st.write(f"Final score: {st.session_state.score} points")
    st.write(f"Cases completed: {len(CASES)}")

    if st.button("Play Again"):
        st.session_state.started = False
        st.session_state.answered = False
        st.session_state.finished = False
        st.rerun()


else:
    position = st.session_state.position
    case_number = st.session_state.case_order[position]
    case = CASES[case_number]

    st.write(f"Detective: **{st.session_state.player_name}**")
    st.write(f"Mode: **{st.session_state.mode}**")
    st.write(f"Score: **{st.session_state.score} points**")

    if st.session_state.mode == "Level Mode":
        st.progress((position + 1) / len(CASES))
        st.caption(f"Case {position + 1} of {len(CASES)}")
    else:
        st.caption(f"Endless round: {position + 1}")

    st.divider()

    st.subheader(case["title"])
    st.caption(case["type"])
    st.write(case["story"])

    st.markdown("### Evidence and clues")

    for number, clue in enumerate(case["clues"], start=1):
        st.write(f"{number}. {clue}")

    st.markdown("### Who is responsible?")

    if not st.session_state.answered:
        with st.form(f"answer_form_{position}"):
            suspect = st.radio("Choose a suspect", case["suspects"])
            submit = st.form_submit_button("Submit Answer")

        if submit:
            st.session_state.chosen_suspect = suspect
            st.session_state.answered = True

            if suspect == case["answer"]:
                st.session_state.score += 100

            st.rerun()

    else:
        if st.session_state.chosen_suspect == case["answer"]:
            st.success("Correct! You earned 100 points.")
        else:
            st.error(f"The strongest suspect is {case['answer']}.")

        st.markdown("### Case explanation")
        st.write(case["explanation"])

        if st.button("Continue to Next Case"):
            next_case()
            st.rerun()
