import argparse
import requests
import sys
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

parser = argparse.ArgumentParser(description='Check API status.')
parser.add_argument("--url", default="https://api.github.com/repos/python/cpython", help="API URL to check",)

args = parser.parse_args()


try:
   
   response = requests.get(args.url)
   
   if response.status_code == 200:
    print("API IS UP")
    logging.info("API IS UP")
    sys.exit(0)
   else:
    print("API IS DOWN", response.status_code)
    logging.error("API IS DOWN - Status code: %s")
    sys.exit(1)

except requests.exceptions.MissingSchema:
    print("ERROR: URL must start with http:// or https://")
    logging.error("API IS DOWN - Status code: %s")
    exit(1)

except requests.exceptions.ConnectionError:
    print("API IS DOWN - Could not connect (domain unreachable)")
    logging.error("API IS DOWN - Status code: %s")
    exit(1)

except requests.exceptions.Timeout:
    print("API IS DOWN - Request timed out")
    logging.error("API IS DOWN - Status code: %s")
    exit(1)

except requests.exceptions.RequestException as e:
    print("API IS DOWN - Unexpected error:", e)
    logging.error("API IS DOWN - Status code: %s")
    exit(1)
    