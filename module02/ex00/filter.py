import argparse
import sys
def args():
    parser = argparse.ArgumentParser()
    parser.add_argument ( "--input", required=True )
    parser.add_argument ( "--level", required=True )
    args = parser.parse_args()
    return args
argument = args ()
inp = argument.input
grade = argument.level
def opens (inp):
    rows = [] 
    with open (inp, "r") as file :
        for row in file:
            line = row
            rows.append(line)
        return rows

def filter_lines (lines, lvl):
   lvls = []
   for line in lines :
     if line.startswith(lvl + " ") :
         lvls.append(line)
   return lvls
if __name__ == "__main__":
  try : 
   readed = opens (inp)
   filtered = filter_lines (readed, grade)
   if not filtered :
     print ("this level not found") 
     sys.exit(1)
   else :
     for line in filtered :
      print (line)
  except FileNotFoundError : 
      print("file not found ")
      sys.exit(1)




