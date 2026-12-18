from pathlib import Path
import subprocess
import pytest 
import json
@pytest.fixture
def temp_files (tmp_path: Path) :
  put_  =  tmp_path/ "test.json"
  out_ = tmp_path/ "result.json"
  
  return put_, out_

def test_empty (temp_files: tuple) :
  input_files = temp_files[0]
  output_files = temp_files[1]
  
  input_files.write_text("[]")
  subprocess.run (["python3","summary.py","--input", str(input_files), "--output", str(output_files)])
  result = output_files.read_text()
  jojo = json.loads(result)
  assert jojo == {}

def test_normal(temp_files: tuple) :
  input_files = temp_files[0]
  output_files = temp_files[1]
  inpo = ("""
  [
     {
        "service": "web",
        "level": "ERROR",
        "message": "Connection timeout",
        "timestamp": "2026-12-06 08:15:00"
     },
     {
        "service": "web",
        "level": "INFO",
        "message": "Server started",
        "timestamp": "2026-12-06 08:16:00"
     },
     {
        "service": "database",
        "level": "ERROR",
        "message": "Database connection failed",
        "timestamp": "2026-12-06 08:17:00"
     },
     {
        "service": "web",
        "level": "ERROR",
        "message": "Request failed",
        "timestamp": "2026-12-06 08:18:00"
     }
  ]
     """)
  input_files.write_text(inpo)
  subprocess.run (["python3",
                   "summary.py",
                   "--input",
                   str(input_files),
                   "--output",
                   str(output_files)])
  result = output_files.read_text()
  jojo = json.loads(result)
  assert jojo == {
    "web": 2,
    "database": 1
}
def test_json (temp_files: tuple) :
  input_files = temp_files[0]
  output_files = temp_files[1]
  inpo = '{"service": "web", "level": "ERROR"'
  input_files.write_text(inpo)
  process = subprocess.run(["python3","summary.py","--input", str(input_files), "--output", str(output_files)])
  assert process.returncode != 0 

def test_missing (temp_files: tuple) :
  input = temp_files [0]
  inpo = '''
    {
        "level": "ERROR",
        "message": "Connection timeout"
    }
'''
  input.write_text(inpo)
  
  process = subprocess.run (["python3", "summary.py", "--input", str(input)])
  assert process.returncode != 0 
  
def test_multy(temp_files:tuple) :
     input_file= temp_files[0]
     output_file = temp_files[1]
     inpo = '''[
    {
        "service": "web",
        "level": "ERROR"
    },
    {
        "service": "api",
        "level": "ERROR"
    },
    {
        "service": "web",
        "level": "ERROR"
    },
    {
        "service": "database",
        "level": "ERROR"
    },
    {
        "service": "api",
        "level": "INFO"
    }
   ]'''
     input_file.write_text(inpo)
     subprocess.run(["python3", "summary.py", "--input", str(input_file), "--output", str(output_file)])
     with open (output_file, "r") as file :
      jojo = json.load(file)
      assert jojo  == {
      "api": 1,
      "database": 1,
      "web": 2
      }