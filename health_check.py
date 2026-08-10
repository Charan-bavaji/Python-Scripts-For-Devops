import subprocess
import sys
import requests
import json
import logging

logging.basicConfig(filename='health_check.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

all_healthy = True  

with open("config.json", 'r') as f:
    config = json.load(f)


for server in config["servers_to_ping"]:
    result = subprocess.run(["ping", "-c", "1", server], capture_output=True, text=True)
    if result.returncode == 0:
        print(f"{server} is reachable.")
        logging.info(f"{server} is reachable.")
    else:
        all_healthy = False
        print(f"{server} is not reachable.")
        logging.error(f"{server} is not reachable.")


for api in config["apis_to_check"]:
    try:
        response = requests.get(api, timeout=5)
        if response.status_code == 200:
            print(f"{api} IS UP")
            logging.info(f"{api} IS UP")
        else:
            all_healthy = False
            print(f"{api} IS DOWN - Status code: {response.status_code}")
            logging.error(f"{api} IS DOWN - Status code: {response.status_code}")
    except requests.exceptions.RequestException as e:
        all_healthy = False
        print(f"{api} IS DOWN. Error: {e}")
        logging.error(f"{api} IS DOWN. Error: {e}")


if all_healthy:
    logging.info("All servers and APIs are healthy.")
    print("All systems healthy.")
    sys.exit(0)
else:
    logging.error("Some servers or APIs are not healthy.")
    print("Some systems are down.")
    sys.exit(1)