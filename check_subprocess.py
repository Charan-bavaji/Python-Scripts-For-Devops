import subprocess
import argparse



parser = argparse.ArgumentParser(description="Ping a server.")
parser.add_argument("--server", default="google.com", help="Server to ping (default: google.com)")

args = parser.parse_args()

server = args.server
# server = "gogle.com"  

result = subprocess.run(["ping","-c","2",server], capture_output=True, text=True)

if result.returncode == 0:
    print("SERVER UP")
else:
    print("SERVER DOWN")
    print("Error:", result.stderr)

