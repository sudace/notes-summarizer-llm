import mysql.connector
import os

db = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="123abc"
)
     
agent = db.cursor()

"""
##makes database calles testdb##
agent.execute("CREATE DATABASE sim_db")

##makes "testdb" database is it doesnt already exist##
agent.execute("CREATE DATABASE IF NOT EXISTS testdb")

##show databases##
agent.execute("SHOW DATABASE")
for db in agent:
    print(db)
"""

##selects database for use##
agent.execute("USE testdb")

"""
##creates table "students" with name and age varibles##
agent.execute("CREATE TABLE students (name VARCHAR(255), age INT(10))")

##show all tables##
agent.execute("SHOW TABLES")
for tb in agent:
    print(tb)
"""

"""
sqlFormula = "INSERT INTO students (name, age, ADDY_ID) VALUES (%s, %s, %s)"

kids = [("koko", 2, 10),
        ("cam", 52, 11),
        ("ace", 42, 12),
        ("tim", 26, 13),
        ("tommy", 422, 14),
        ("sammuel", 24, 15)]

s1 = ("sam", 22, 16)
##andd 1 line##
agent.execute(sqlFormula, s1)

## add many lines##
agent.executemany(sqlFormula, kids)

## updates table in database##
db.commit()

"""

"""
##"SELECT * FROM"--- selects all data
agent.execute("SELECT * FROM students")

##gets all rows from last executed statment##
all_data = agent.fetchall()

for row in all_data:
    print(row)

agent.execute("SELECT age FROM students")
## gets the first data point##
all_data = agent.fetchone()

for row in all_data:
    print(row)

"""

"""
## WHERE looking for smth specific....LIKE looking for something containing##
##                          '%...'- ends with...  '%...%' - wihtin it   '...%'-begins with##
#search = "SELECT * FROM students WHERE name = 'sam'"
#earch = "SELECT * FROM students WHERE name LIKE '%am'"
#arch = "SELECT * FROM students WHERE age LIKE '%4%'"

#agent.execute(arch)

#result = agent.fetchall()

#for r in result:
#    print(r)
"""

"""
sql = "UPDATE students SET age = 18 WHERE name = 'cam'"

agent.execute(sql)

db.commit()

##'LIMIT #' showes the first # data entries##
agent.execute("SELECT * FROM students LIMIT 7")
agent.fetchall()

##'LIMIT #' showes # data entries besides the first OFFSET ###
agent.execute("SELECT * FROM students LIMIT 5 OFFSET 2")

data = agent.fetchall()

for r in data:
    print(r)
"""

"""
##"ORDER" orders alphabetically/numerically##
order = "SELECT * FROM students ORDER BY age"

##"ORDER" orders alphabetically/numerically in the decending order##
order = "SELECT * FROM students ORDER BY name DESC"

agent.execute(order)

data = agent.fetchall()

for r in data:
    print(r)
"""

"""
## delets ALL instances of the targeted data##
delete = "DELETE FROM students WHERE name = 'sam'"

##deletes table is it exist##
drop_tb = "DROP TABLE IF EXISTS students"

agent.execute(delete)

db.commit()

agent.execute("SELECT * FROM students")

data = agent.fetchall()

for d in data:
    print(d)
"""


"""
def search_func(item_detail):
    #you can specify what showes instead of using '*' for everything
    sql_name = f"SELECT * FROM students WHERE name LIKE '%{item_detail}%' OR age LIKE '%{item_detail}%'"

    sql = sql_name

    

    agent.execute(sql)
    data = agent.fetchall()
    for k in data:
        print(k)

def search():
    search_input = input("Person details...")
    search_func(search_input)

search()    
"""



'''
agent.execute("SHOW TABLES")
#for k in agent:
#    print(k)


agent.execute("""CREATE TABLE IF NOT EXISTS address(
              ADDY_ID VARCHAR(10) PRIMARY KEY,
              State VARCHAR(10),
              City VARCHAR(15),
              Street_name VARCHAR(10),
              house_num INT(7)
              )""")

#agent.execute("UPDATE students SET ADDY_ID = '06' WHERE name = 'tammy'")
#agent.execute("DELETE from students where name = 'ace' and ADDY_ID > 1")

homes = [("15", "CA", "San Diego", "GoGo dr", 4525),
    ("14", "TX", "Franklin", "Steve dr", 45435),
    ("13", "OH", "Alexandria", "Steel st", 9463),
    ("10", "RI", "Savannah", "Cant dr", 964),
    ("16", "SD", "Cheyenne", "Math st", 596),
    ("11", "NJ", "Springfield", "Water ln", 96343),
    ("09", "CA", "Madison", "Tofu ave", 8254),
    ("03", "TX", "China", "Kite dr", 5852),
    ("07", "CO", "Rainbow City", "Feel dr", 98746),
    ("12", "WY", "Blue Grass", "Small ave", 32489),
    ("02", "OH", "Pink", "Fast dr", 7523),
    ("06", "LA", "Cool", "Last ln", 3514),
    ("19", "LA", "Cool", "Bazooka st", 985632)]


sql = "INSERT INTO address(ADDY_ID, State, City, Street_name, house_num) VALUES(%s,%s,%s,%s,%s)"
agent.executemany(sql, homes)
db.commit() 


join = "SELECT students.name, students.age, address.State FROM students JOIN address ON students.ADDY_ID = address.ADDY_ID WHERE students.age >15 AND students.age <50"

agent.execute(join)
#for k in agent:
#    print(k)
'''


