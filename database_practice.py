import mysql.connector
import os

db = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="123abc"
)
     
     
agent = db.cursor()
agent.execute("USE sim_db")
"""
agent.execute('''CREATE TABLE IF NOT EXISTS items(
	ITEM_ID VARCHAR(10) PRIMARY KEY,
    Name VARCHAR(255),
    Disc TEXT,
    Location VARCHAR(255),
    Pic VARCHAR(255),
    Quantity INT(10)
              )''')
"""
sensors = [("Accelerometer", "measures acceleration and gravity",4,"null"),
           ("Barometric sensor", "measures air pressure",9,"null" ),
           ("Light sensor", "measures surrounding light levels",5,"null" ),
           ("weight sensor", "measures weight",4,"null" ),
           ("lydar", "measures distance",7,"null" )]
"""  
agent.execute('''CREATE TABLE IF NOT EXISTS students(
	`H#` VARCHAR(10) PRIMARY KEY,
    Team_ID VARCHAR(10),
    FName VARCHAR(255),
    LName VARCHAR(255)
              )''')
"""

kids = [('Fitz','Clement', 'H12346554'),
        ('Dottie','Jon', 'H41886554'),
        ('Zoe','Farrell', 'H41241111'),
        ('Slade','Sid', 'H09876554'),
        ('George','Raylene', 'H01176554'),
        ('Dorcas','Dolly', 'H41240099'),
        ('Ross','Liliana', 'H40932554'),
        ('Bev','Lorinda', 'H41289434')]

insert_kids = "INSERT INTO students (first_name, last_name, student_id) VALUES (%s,%s,%s)"
agent.executemany(insert_kids, kids)

insert_item = "INSERT INTO sensors (item_name, descrip, inventory_qty, item_img) VALUES (%s,%s,%s,%s)"
#agent.executemany(insert_item, sensors)

"""
agent.execute('''CREATE TABLE IF NOT EXISTS team(
    Id INT(10) PRIMARY KEY,          
	Team_ID VARCHAR(10),
    ITEM_ID VARCHAR(10)          
              )''')
"""
## make an event that reduced the qty from the item table when an item is added to a team
assign = [(10,1,"Ls3123"),
          (11,1,"Ws1132"),
          (12,2,"Bs1213"),
          (13,2,"Ld1113"),
          (14,2,"Ac1123"),
          (15,3,"Ws1132"),
          (16,3,"Ld1113"),
          (17,3,"Ac1123"),]

assignment = "INSERT INTO team (Id,Team_ID, ITEM_ID) VALUES (%s,%s,%s)"
#agent.executemany(assignment, assign)
#db.commit()

join = "SELECT students.FName, items.ITEM_ID FROM students JOIN team ON students.Team_ID = team.Team_ID JOIN items ON team.ITEM_ID = items.ITEM_ID WHERE team.Team_ID = 2"
#agent.execute(join)
#for k in agent:
 #   print(k)


 