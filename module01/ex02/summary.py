from reader import read_events
import sys
def summarize(events) :
    counts = {}
    for event in events:
        if event in counts:
            counts[event] += 1
        else:
            counts[event] = 1        
    return counts
if __name__ == "__main__":
   if len(sys.argv) != 2 :
    print("invalid input")
    sys.exit(1)
   try:   
     file = read_events (sys.argv[1])
     result= summarize(file)
     for event in sorted(result):
      print (f"{event}:{result[event]}",end = " ")  
   except FileNotFoundError:
     print("file not found")
     sys.exit(1)
        
