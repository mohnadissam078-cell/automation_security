import csv 
from summary import summarize
import sys

def csv_reader (path) : 
    with open (path, "r") as file :
        reader = csv.DictReader (file)
        if reader.fieldnames is None:
            print("empty file")
            return
        if "service"  not in reader.fieldnames or "status" not in reader.fieldnames :
            print ("Missing requierd column")
            return
        list = []
        for row in reader :
            list.append (row ['service'])
        return list
def csv_writer(path, dic_serv):
    with open( path, "w", newline = "" ) as file:
        writer = csv.DictWriter(file, fieldnames = ["service", "count"])
        writer.writeheader()
        for service in sorted (dic_serv) :
            writer.writerow({"service": service, "count": dic_serv[service]})
if __name__ == "__main__":
   try:
     list_serv = csv_reader ("fixtures/test.csv")

     if list_serv is None:
             sys.exit(1)

     dic_serv = summarize (list_serv)
     csv_writer ("report.csv", dic_serv)

   except FileNotFoundError:
     print("File not found.")