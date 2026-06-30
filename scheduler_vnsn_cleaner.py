import os
import time
import yaml
import logging
import schedule
import requests

# Specify the path to your YAML file
config_path = 'config.yaml'

# Read the YAML file
with open(config_path, 'r') as file:
    config = yaml.safe_load(file)

def configure_logging(log_file_path='example.log'):
    # Configure logging to write logs to both the console and a file
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s [%(levelname)s]: %(message)s',
        handlers=[
            logging.FileHandler(log_file_path),
            logging.StreamHandler()
        ]
    )

def request_clean_vnpsn(url, auth):
    payload = {}
    headers = {
        'Authorization': 'Bearer ' + auth
    }

    logging.info(f"GET request to " + url)
    response = requests.request("GET", url, headers=headers, data=payload)

    # Check if the response is successful
    if response.status_code == 200:
        resdata = response.json()
        for res in resdata:
            logging.info("Success drop virtual npsn:" + res["vnpsn"])
    else:
        logging.info(f"Request failed with status code {response.status_code}")

def job():
    logging.info("Job is running...")

    apiconfig = config.get('api', {})
    url = apiconfig.get('url')
    auth = apiconfig.get('auth')

    request_clean_vnpsn(url, auth)

    
if __name__ == '__main__':
    # Configure logging with the default log file path
    configure_logging()
    logging.info("App go go go..")

    schedule.every().day.at(config.get("cron_every")).do(job)
    #schedule.every(1).seconds.do(job) 

    while True:
        schedule.run_pending()
        time.sleep(1)
