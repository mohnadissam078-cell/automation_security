import sys
info=0
warn=0
error=0
for line in sys.stdin:
    words= line.split()
    for word in words:
      if word == "INFO":
       info +=1
      elif word == "WARN":
       warn += 1
      elif word == "ERROR":
       error +=1
print(f"INFO={info} WARN={warn} ERROR={error}")
       
