from prettytable  import PrettyTable
table=PrettyTable()
table.add_column("city_name",['udupi','bajje','bramhavara','manglore','manipal','kodachadri'])
table.add_column("beanches",['malpe','marvanthi','kodiyal','kappu','gokarna','saint mary\'s island'])
table.add_column("visited",['yes,yes','no,no','yes,no','yes,yes','yes,no','no,no'])
table.align='l'
print(table)