import argparse
import os
import json
import subprocess

parser = argparse.ArgumentParser(description="Read input from a JSON file.  ")
parser.add_argument("--env", default="dev", help="Environment to use (default: dev)")
parser.add_argument("--region", help= "AWS region", default="us-east-1")

args = parser.parse_args()
# 1 Command-line arguments
print("----- From Command-line arguments -----")
print("Environment:", args.env)
print("Region:", args.region)

# 2 env variables
db_user = os.environ.get("DB_USER", "default_user")

print("\n---- From environment variable ----")
print("DB User:", db_user)

# 3 Config file 
with open("config.json", "r") as f:
    config = json.load(f)

print("\n---- From config file ----")
print("App name:", config["app_name"])
print("Servers:", config["servers"])