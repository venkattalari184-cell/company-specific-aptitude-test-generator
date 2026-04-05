import streamlit as st
import time

st.set_page_config(page_title="Aptitude Test", layout="centered")
st.title("🎯 Company Specific Aptitude Test")

# ---------------- SESSION ----------------
defaults = {
    "users": {},
    "logged_in": False,
    "user": "",
    "exam_started": False,
    "start_time": None,
    "end_time": None,
    "company": "",
    "name": "",
    "roll": "",
    "email": "",
    "branch": "",
    "submitted": False
}

for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ---------------- QUESTIONS (10 EACH) ----------------
question_bank = {
    "TCS": [
        {"q":"2+3=?","opt":["4","5","6","7"],"ans":"5"},
        {"q":"10/2=?","opt":["2","5","8","6"],"ans":"5"},
        {"q":"Square of 5?","opt":["10","25","20","30"],"ans":"25"},
        {"q":"15-7=?","opt":["6","7","8","9"],"ans":"8"},
        {"q":"3*4=?","opt":["7","10","12","14"],"ans":"12"},
        {"q":"20% of 100?","opt":["10","20","30","40"],"ans":"20"},
        {"q":"Next: 2,4,6,?","opt":["7","8","9","10"],"ans":"8"},
        {"q":"12+8=?","opt":["18","19","20","21"],"ans":"20"},
        {"q":"5^2=?","opt":["10","20","25","15"],"ans":"25"},
        {"q":"9-3=?","opt":["3","4","5","6"],"ans":"6"}
    ],
    "Infosys": [
        {"q":"Capital of India?","opt":["Delhi","Mumbai","Chennai","Kolkata"],"ans":"Delhi"},
        {"q":"5*6=?","opt":["25","30","35","40"],"ans":"30"},
        {"q":"10+15=?","opt":["20","25","30","35"],"ans":"25"},
        {"q":"8*8=?","opt":["56","64","72","80"],"ans":"64"},
        {"q":"100/4=?","opt":["20","25","30","40"],"ans":"25"},
        {"q":"Odd one: 2,3,4,7","opt":["2","3","4","7"],"ans":"4"},
        {"q":"7+8=?","opt":["14","15","16","17"],"ans":"15"},
        {"q":"6^2=?","opt":["12","24","36","48"],"ans":"36"},
        {"q":"3+9=?","opt":["10","11","12","13"],"ans":"12"},
        {"q":"20-10=?","opt":["5","10","15","20"],"ans":"10"}
    ],
    "Wipro": [
        {"q":"4^2=?","opt":["8","12","16","20"],"ans":"16"},
        {"q":"15-5=?","opt":["5","10","15","20"],"ans":"10"},
        {"q":"6+6=?","opt":["10","11","12","13"],"ans":"12"},
        {"q":"7*3=?","opt":["18","20","21","24"],"ans":"21"},
        {"q":"18/3=?","opt":["5","6","7","8"],"ans":"6"},
        {"q":"Next: 1,3,5,?","opt":["6","7","8","9"],"ans":"7"},
        {"q":"9+1=?","opt":["8","9","10","11"],"ans":"10"},
        {"q":"2^3=?","opt":["6","8","10","12"],"ans":"8"},
        {"q":"11-1=?","opt":["9","10","11","12"],"ans":"10"},
        {"q":"14+6=?","opt":["18","19","20","21"],"ans":"20"}
    ]
}

# ---------------- REGISTER ----------------
def register():
    st.subheader("📝 Register")
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")

    if st.button("Register"):
        if u in st.session_state.users:
            st.error("User already exists")
        else:
            st.session_state.users[u] = p
            st.success("Registered Successfully")

# ---------------- LOGIN ----------------
def login():
    st.subheader("🔐 Login")
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")

    if st.button("Login"):
        if u in st.session_state.users and st.session_state.users[u] == p:
            st.session_state.logged_in = True
            st.session_state.user = u
        else:
            st.error("Invalid Credentials")

# ---------------- DETAILS ----------------
def details():
    st.subheader("📋 Student Details")

    name = st.text_input("Full Name")
    roll = st.text_input("Roll Number")
    email = st.text_input("Email")
    branch = st.selectbox("Branch", ["CSE","ECE","EEE","MECH"])
    comp = st.selectbox("Select Company", ["TCS","Infosys","Wipro"])

    if st.button("Start Exam"):
        if name.strip() and roll.strip() and email.strip():
            st.session_state.name = name
            st.session_state.roll = roll
            st.session_state.email = email
            st.session_state.branch = branch
            st.session_state.company = comp

            st.session_state.exam_started = True
            st.session_state.start_time = time.time()
            st.session_state.end_time = time.time() + 120  # 2 mins
        else:
            st.warning("Please fill all details")

# ---------------- EXAM ----------------
def exam():
    st.subheader(f"🧠 {st.session_state.company} Test")

    qlist = question_bank[st.session_state.company]

    # ⏳ REAL-TIME TIMER (NO LOOP BUG)
    remaining = int(st.session_state.end_time - time.time())

    if remaining <= 0:
        st.error("⏰ Time Up!")
        st.session_state.submitted = True
        st.rerun()

    st.warning(f"⏳ Time Remaining: {remaining} sec")

    # Questions
    for i, q in enumerate(qlist):
        st.radio(q["q"], q["opt"], key=f"q{i}")

    if st.button("Submit"):
        st.session_state.submitted = True
        st.rerun()

    # 🔥 Auto refresh every second
    time.sleep(1)
    st.rerun()

# ---------------- RESULT ----------------
def result():
    st.subheader("📊 Result")

    qlist = question_bank[st.session_state.company]
    answers = [st.session_state.get(f"q{i}") for i in range(len(qlist))]

    correct = sum(1 for i, q in enumerate(qlist) if answers[i] == q["ans"])
    total = len(qlist)
    percent = (correct / total) * 100
    time_taken = int(time.time() - st.session_state.start_time)

    st.write(f"👤 Name: {st.session_state.name}")
    st.write(f"🏢 Company: {st.session_state.company}")
    st.write(f"📈 Score: {correct}/{total}")
    st.write(f"📊 Percentage: {percent:.2f}%")
    st.write(f"⏱ Time Taken: {time_taken} sec")

    if correct == total:
        st.success("PASS 🎉")
    else:
        st.error("FAIL ❌")

        if st.button("Retake Exam"):
            st.session_state.exam_started = False
            st.session_state.submitted = False
            st.session_state.start_time = None
            st.session_state.end_time = None

            for i in range(len(qlist)):
                if f"q{i}" in st.session_state:
                    del st.session_state[f"q{i}"]

            st.rerun()

# ---------------- MAIN ----------------
menu = ["Register", "Login"]
choice = st.sidebar.selectbox("Menu", menu)

if not st.session_state.logged_in:
    if choice == "Register":
        register()
    else:
        login()
else:
    st.sidebar.success(f"Welcome {st.session_state.user}")

    if not st.session_state.exam_started:
        details()
    elif not st.session_state.submitted:
        exam()
    else:
        result()
