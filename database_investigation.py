#database_investigation.py


import sqlite3

url = "C:\\Users\\chinnan\\OneDrive - Cadence Design Systems Inc\\Desktop\\PY Training\\users.db"
conn = sqlite3.connect(url)

#structured query language  - SQL
#Goal of sql was to create a language that was human readable
sql = "SELECT * FROM users"

cur = conn.execute(sql)

#for record in cur:



sql = """INSERT INTO users 
        (name, email, active) 
        VALUES('Vicki', 'vicki@gmail.com', 1)"""

print(users)

conn.execute(sql)
conn.commit()
  



sql = "DELETE FROM users WHERE id =8"
conn.execute(sql)
conn.commit


conn.close()

#this one needs a refresh
