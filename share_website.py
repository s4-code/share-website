import os
import threading
import subprocess
import re
from pathlib import Path
import argparse



def p1():
    subprocess.run(["python3","-m","http.server","8080"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def p2():
    process = subprocess.Popen(["cloudflared", "tunnel", "--url", "http://localhost:8080"],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    for line in process.stdout:
        match = re.search(r"https://[a-zA-Z0-9-]+\.trycloudflare\.com",line)
        if match:
            url = match.group()
            print( url)
            break
def get_url():    
    t1 = threading.Thread(target=p1)
    t2 = threading.Thread(target=p2)
    t1.start()
    t2.start()
def main(path):
    if os.path.exists(path):
        f = Path(path)
        if f.is_dir():
            os.chdir(path)
            get_url()
        else:
            print("that not directory") 
    else:
        print("that path is not found")
        
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="share website tool")
    parser.add_argument("--folder","-f",type=str,required=True)
    args = parser.parse_args()
    main(args.folder)