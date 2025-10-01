import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

conn = sqlite3.connect("fitness.db",check_same_thread=False)  #ye line aik database file bna rhi ha jiska name fitness.db ha.
c = conn.cursor()    ##ye aik cursor object banata ha jo queries run krne k kam aata ha.
c.execute("""CREATE TABLE IF NOT EXISTS fitness
             (date TEXT, steps INTEGER, workout TEXT, duration INTEGER, calories INTEGER)""")
conn.commit()  #ye line database main changes ko save krti han

st.title("🏋️ Fitness Tracking App")
st.subheader("➕ Log Your Fitness Activity")
with st.form("log_form"):
    date = st.date_input("Date", datetime.today())
    steps = st.number_input("Steps Walked", min_value=0)
    workout = st.text_input("Workout (e.g., Running, Yoga, Gym)")
    duration = st.number_input("Duration(minutes)", min_value=0)
    calories = st.number_input("Calories Burned", min_value =0)
    submitted = st.form_submit_button("Add Entry")

    if submitted:
        c.execute("INSERT INTO fitness VALUES (?,?,?,?,?)",
              (str(date), steps, workout, duration, calories))
        conn.commit()
        st.success("Activity logged successfully ✅")


##show data
st.subheader("📊 Your Fitness Records")
df = pd.read_sql("SELECT * FROM fitness", conn)  ##ye database se sari entries uthata ha aur pandas Dataframe me store karta ha

if not df.empty:
    st.dataframe(df)  ##agar database khali nhi ha to rk table show kre ga screen pe  
    st.subheader("📆 Daily Summary")  
    today = str(datetime.today().date())
    today_data = df[df["date"]==today]
    if not today_data.empty:
        st.write(today_data)

    st.subheader("📈 Weekly Progress")
    df["date"] = pd.to_datetime(df["date"])
    weekly = df.groupby("date")[["steps", "calories"]].sum().reset_index()


    fig, ax = plt.subplots()
    ax.plot(weekly["date"], weekly["steps"], marker="o", label="Steps")
    ax.plot(weekly["date"], weekly["calories"], marker="s", label="Calories")
    ax.legend()
    plt.xticks(rotation=45)
    st.pyplot(fig)
else:
    st.info("No records yet.Please add your fitness activity above")
    

                  
