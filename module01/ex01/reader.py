from pathlib import Path
import sys
def read_events(path):
    events=[]
    file=Path(path)
    content=file.read_text()
    lines= content.splitlines()
    for line in lines:
        clean = line.strip()
        if clean != "":
            events.append(clean)
    return events
def main():
    if len(sys.argv) != 2:
      print("invalid input")
      sys.exit(1)
    try:
      data=read_events(sys.argv[1])
      print (data)
    except FileNotFoundError:
      print("file not found")
      sys.exit(1)
if __name__ == "__main__":
    main()

