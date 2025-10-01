import sqlite3 as sq

banco = sq.connect('teste.db')

cursor = banco.cursor()

#cursor.execute('CREATE TABLE teste (Nome TEXT, idade integer, ra  integer)')

cursor.execute('INSERT INFO ("sabino", 23, 126751287537) INTO teste')

banco.commit()