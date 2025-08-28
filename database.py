import _sqlite3

def connect():
    con = _sqlite3.connect("expense.db")
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE,
                password TEXT)
""")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                userid INTEGER,
                date TEXT,
                category TEXT,
                amount REAL,
                description TEXT)
""")
    con.commit()
    con.close()

def registeruser(username, password):
    con = _sqlite3.connect("expense.db")
    cur = con.cursor()
    try:
        cur.execute("INSERT INTO users(username, password) VALUES(?,?)",(username, password))
        con.commit()
        print("user registered")
    except:   
        print("user already exsist")
    con.close()

def loginuser(username, password):
    con = _sqlite3.connect("expense.db")
    cur = con.cursor()
    cur.execute("SELECT id FROM users WHERE username =? AND password =?",(username, password))
    row = cur.fetchone()
    con.close()
    if row:
        return row[0]
    else:
        return None
  

def addexpense(userid, date,category,amount,description):
    try:
        con = _sqlite3.connect("expense.db")
        cur = con.cursor()
        cur.execute("INSERT INTO expenses(userid,date,category,amount,description) VALUES (?,?,?,?,?)", (userid,date,category,amount,description))
        con.commit()
        con.close()
        print("Expense Added Sucessfully")
    except Exception as err:
        print(f"we cannot add the expenses we get an error as {err}")

def viewexpense(userid):
    con = _sqlite3.connect("expense.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM expenses WHERE userid = ?", (userid,))
    rows = cur.fetchall()
    con.close()
    total = sum(row[4] for row in rows)
    return rows, total


def deleteexpense(userid):
    con = _sqlite3.connect("expense.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM expenses WHERE userid = ?", (userid,))
    rows = cur.fetchall()
    for row in rows:
        print(row)
    expense_id = int(input("enter the id you want to delete :- "))
    cur.execute("DELETE FROM expenses WHERE id = ? AND userid = ?", (expense_id,userid))
    con.commit()
    con.close()
    print(f"Expense deleted successfully.")

def updateexpense(userid):
    con = _sqlite3.connect("expense.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM expenses WHERE userid = ?", (userid,))
    rows = cur.fetchall()
    for row in rows:
        print(row)
    expense_id = int(input("enter the id you want to update :- "))

    cur.execute("SELECT date,category,amount,description FROM expenses WHERE id = ? AND userid = ?", (expense_id,userid))
    olddata = cur.fetchone()
    if not olddata:
        print("Wrong ID no data found")
    
    olddate, oldcategory, oldamount, olddescription = olddata

    print("\nPress Enter to keep old value, or type new value to update.\n")

    newdate = input(f"Date [{olddate}]: ").strip()
    if newdate == "":
        newdate = olddate
    newcategory = input(f"Category [{oldcategory}]: ").strip()
    if newcategory == "":
        newcategory = oldcategory
    newamount = input(f"Amount [{oldamount}]: ").strip()
    if newamount == "":
        newamount = oldamount
    newdescription = input(f"Description [{olddescription}]: ").strip()
    if newdescription == "":
        newdescription = olddescription

    cur.execute("""UPDATE expenses 
        SET date = ?, category = ?, amount = ?, description = ?
        WHERE id = ? AND userid = ? """,(newdate, newcategory, newamount, newdescription, expense_id, userid))
    con.commit()
    con.close()
    print("Data updated sucessfully")

