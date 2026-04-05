import streamlit as st
import json

# --- Sample questions ---
questions = [
    {
        "q": "How often do you write down what you learned each day?",
        "opts": [("Always", 3), ("Sometimes", 2), ("Never", 1)]
    },
    {
        "q": "Do you reflect on your mistakes?",
        "opts": [("Always", 3), ("Sometimes", 2), ("Never", 1)]
    }
]

# --- Score interpretation ---
def interpret_score(score):
    if score >= 5:
        return "High Reflection"
    elif score >= 3:
        return "Moderate Reflection"
    else:
        return "Low Reflection"

# --- Save JSON ---
def save_json(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)

# --- Session state init ---
if "started" not in st.session_state:
    st.session_state.started = False

if "submitted" not in st.session_state:
    st.session_state.submitted = False

# --- Title ---
st.title("Daily Reflection & Self-Assessment Survey")

# --- User info ---
name = st.text_input("Given Name")
surname = st.text_input("Surname")
dob = st.text_input("Date of Birth (YYYY-MM-DD)")
sid = st.text_input("Student ID")

# --- Start button ---
if st.button("Start Survey"):
    if name and surname and dob and sid:
        st.session_state.started = True
    else:
        st.warning("Please fill all fields first.")

# --- Survey ---
if st.session_state.started:

    with st.form("survey_form"):
        total_score = 0
        answers = []

        for i, q in enumerate(questions):
            labels = [opt[0] for opt in q["opts"]]

            st.radio(
                f"{i+1}. {q['q']}",
                labels,
                key=f"q{i}"
            )

        submitted = st.form_submit_button("Submit")

        if submitted:
            st.session_state.submitted = True

            for i, q in enumerate(questions):
                choice = st.session_state[f"q{i}"]

                score = next(val for label, val in q["opts"] if label == choice)
                total_score += score

                answers.append({
                    "question": q["q"],
                    "selected_option": choice,
                    "score": score
                })

            result = interpret_score(total_score)

            # Save to session
            st.session_state.result = result
            st.session_state.total_score = total_score
            st.session_state.answers = answers

# --- Show results ---
if st.session_state.submitted:

    st.markdown("## 📊 Your Reflection Level")
    st.write(f"Total Score: {st.session_state.total_score}")
    st.write(f"Result: {st.session_state.result}")

    data = {
        "name": name,
        "surname": surname,
        "dob": dob,
        "student_id": sid,
        "total_score": st.session_state.total_score,
        "result": st.session_state.result,
        "answers": st.session_state.answers
    }

    filename = f"{sid}_reflection_result.json"
    save_json(filename, data)

    st.success(f"Results saved as {filename}")

    st.download_button(
        "Download your result",
        json.dumps(data, indent=2),
        file_name=filename
    )

