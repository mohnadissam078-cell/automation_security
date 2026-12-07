import argparse
import sys
import json

def json_reader(inp) :
    with open (inp, "r") as file :
        data = json.load(file)
        return data
    
def json_writer(important, name) :
   with open (name, "w") as input_file:
      json.dump(important, input_file)
    
if __name__ == "__main__"  :
    
    parser = argparse.ArgumentParser()
    
    parser.add_argument ("--input", required=True)
    
    parser.add_argument ("--output", required=True)
    
    args = parser.parse_args()
    
    inp = args.input
    
    oup = args.output
    
    try:
        
     data = json_reader(inp)
     
     if isinstance(data, list) == True:
        
      for event in data :
       if isinstance(event, dict) == False :
        print ("invalid Type")
        sys.exit(1)
     
     else: 
      print("wrong data type")
      sys.exit(1)
      
     important = {}
     for event in data:
       if "level" in event and "service" in event : 
        
        if event["level"] == "ERROR" :
         
         if event["service"] in important :
             important[event['service']] += 1 
         
         else :
          important[event['service']]= 1
       
       else :
        print ("keys are missing")
        sys.exit(1)
        
     json_writer(important, oup)
     
    except FileNotFoundError :
        print("file not found")
        sys.exit(1)
        
    except json.JSONDecodeError :
      print("wrong JSON")
      sys.exit(1)