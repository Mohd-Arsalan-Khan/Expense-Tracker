import streamlit as st
import pandas as pd
from database import connect, registeruser, loginuser, addexpense
import _sqlite3

connect()

st.set_page_config(page_title="Expense Tracker", page_icon="💰")
st.title("💰 Expense Tracker App")

if "userid" not in st.session_state:
    st.session_state.userid = None

menu = ["Login", "Register"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Register":
    st.subheader("Register New User")
    username = st.text_input("Username", key="reg_user")
    password = st.text_input("Password", type="password", key="reg_pass")
    if st.button("Register"):
        registeruser(username, password)
        st.success("User Registered Successfully")

elif choice == "Login":
    st.subheader("Login")
    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")
    if st.button("Login"):
        userid = loginuser(username, password)
        if userid:
            st.session_state.userid = userid
            st.success("Login Successful")
        else:
            st.error("Login Failed")

if st.session_state.userid:

    st.sidebar.title("Options")
    action = st.sidebar.radio("Choose Action", ["Add Expense", "View Expenses", "Update Expense", "Delete Expense", "Logout"])


    if action == "Add Expense":
        st.subheader("➕ Add New Expense")
        date = st.date_input("Expense Date")
        category = st.text_input("Category")
        amount = st.number_input("Amount", min_value=0.0, step=0.01)
        description = st.text_area("Description")
        if st.button("Add Expense"):
            addexpense(st.session_state.userid, str(date), category, amount, description)
            st.success("Expense Added Successfully")


    elif action == "View Expenses":
        st.subheader("📊 Your Expenses")
        con = _sqlite3.connect("expense.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM expenses WHERE userid = ?", (st.session_state.userid,))
        rows = cur.fetchall()
        con.close()

        if rows:
            df = pd.DataFrame(rows, columns=["ID", "UserID", "Date", "Category", "Amount", "Description"])
            st.dataframe(df.drop(columns=["UserID"]))
            st.write(f"**Total Expense:** {df['Amount'].sum()}")
        else:
            st.info("No expenses found")


    elif action == "Update Expense":
        st.subheader("✏️ Update Expense")
        con = _sqlite3.connect("expense.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM expenses WHERE userid = ?", (st.session_state.userid,))
        rows = cur.fetchall()
        con.close()

        if rows:
            df = pd.DataFrame(rows, columns=["ID", "UserID", "Date", "Category", "Amount", "Description"])
            exp_id = st.selectbox("Select Expense ID to Update", df["ID"].tolist())
            selected = df[df["ID"] == exp_id].iloc[0]

            new_date = st.text_input("Date", selected["Date"])
            new_category = st.text_input("Category", selected["Category"])
            new_amount = st.number_input("Amount", value=float(selected["Amount"]))
            new_description = st.text_area("Description", selected["Description"])

            if st.button("Update"):
                con = _sqlite3.connect("expense.db")
                cur = con.cursor()
                cur.execute("""
                    UPDATE expenses 
                    SET date=?, category=?, amount=?, description=?
                    WHERE id=? AND userid=?
                """, (new_date, new_category, new_amount, new_description, exp_id, st.session_state.userid))
                con.commit()
                con.close()
                st.success("Expense Updated Successfully")
        else:
            st.info("No expenses to update")


    elif action == "Delete Expense":
        st.subheader("🗑️ Delete Expense")
        con = _sqlite3.connect("expense.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM expenses WHERE userid = ?", (st.session_state.userid,))
        rows = cur.fetchall()
        con.close()

        if rows:
            df = pd.DataFrame(rows, columns=["ID", "UserID", "Date", "Category", "Amount", "Description"])
            st.dataframe(df.drop(columns=["UserID"]))
            exp_id = st.selectbox("Select Expense ID to Delete", df["ID"].tolist())

            if st.button("Delete"):
                con = _sqlite3.connect("expense.db")
                cur = con.cursor()
                cur.execute("DELETE FROM expenses WHERE id=? AND userid=?", (exp_id, st.session_state.userid))
                con.commit()
                con.close()
                st.success("Expense Deleted Successfully")
        else:
            st.info("No expenses to delete")

    elif action == "Logout":
        st.session_state.userid = None
        st.info("Logged out successfully!")
