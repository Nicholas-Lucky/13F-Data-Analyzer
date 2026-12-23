# ------------------ Imports ------------------ #
from urllib.request import urlopen, Request
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from gzip import decompress

import requests
import zipfile
import io

from time import sleep
import pandas as pd

import data_processing
# --------------------------------------------- #

def print_debug(s):
    print(f"DEBUG: {s}")

def request_break():
    print_debug("request_break called")

    MAX_ACCESS_RATE_PER_SECOND = 10
    EXTRA_BUFFER_TIME = 0.1
    request_buffer_time_in_seconds = (1 / MAX_ACCESS_RATE_PER_SECOND) + EXTRA_BUFFER_TIME

    sleep(request_buffer_time_in_seconds)

def get_13f_data_sets_url():
    return "https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets"

def get_headers():
    return {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate",
        "Connection": "keep-alive",
        "Host": "www.sec.gov"
    }

def open_sec_13f_site():
    url = get_13f_data_sets_url()
    headers = get_headers()

    request = Request(url, headers=headers)
    page = urlopen(request)

    # In headers we set "Accept-Encoding" to gzip, so we need to decompress the gzip that we get back I think
    html = decompress(page.read())
    
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text()
    # print_debug(text)

    return soup

# Note: So far this is purely for more modularity and readability in the extract_13f_data() function
# I don't really mind deleting this and adding this back into the extract_13f_data() function if we need to
# TODO: This is not tested yet, test it when you can
def download_and_extract_zip_file(url, link, headers, data_folder_path):
    print_debug("got here, before downloading a zip file")

    # Download the zip file into... the ram I think?
    download_url = urljoin(url, link)
    zip_file_response = requests.get(url=download_url, headers=headers)
    content = zip_file_response.content

    # Don't make too many requests too quickly
    request_break()

    print_debug("got here, after maybe downloading a zip file")

    # Extract the zip file contents into our specified data folder
    with zipfile.ZipFile(io.BytesIO(content)) as zf:
        zf.extractall(data_folder_path)

    print_debug("got here, after extracting the zip file into another folder")



def extract_13f_data():
    historical_data = {}

    url = get_13f_data_sets_url()
    headers = get_headers()
    soup = open_sec_13f_site()

    # Source: https://stackoverflow.com/questions/70120185/using-beautiful-soup-to-log-in-web-page-and-download-multiple-zip-files
    # I guess the idea is that zip files are presented as links, which makes sense
    DATA_FOLDER = "automated_extracted_test_data"


    # This is to just download two zip files for now for testing
    zip_files_downloaded = 0

    for link in soup.find_all("a"):
        # print_debug(link["href"])
        # print_debug(link["href"][-4:])

        if link["href"][-4:] == ".zip":
            # Download and extract this particular .zip file
            download_and_extract_zip_file(url=url, link=link["href"], headers=headers, data_folder_path=DATA_FOLDER)

            # This is to just download two zip files for now for testing
            zip_files_downloaded += 1

            # Make dataframes from the extracted data
            data = data_processing.relavant_tsvs_to_dataframes(DATA_FOLDER)

            # Add this data to historical_data
            """ data["submission"] = submission_data_file
                data["coverpage"] = coverpage_data_file
                data["infotable"] = infotable_data_file
                data["merged"] = submission_coverpage_infotable_data_file """
            
            if "submission" not in historical_data:
                historical_data["submission"] = data["submission"]
                historical_data["coverpage"] = data["coverpage"]
                historical_data["infotable"] = data["infotable"]
                historical_data["merged"] = data["merged"]
            else:
                # TODO: This is not tested yet, test it when you can
                updated_submission = pd.concat(objs=[historical_data["submission"], data["submission"]], ignore_index=True)
                updated_coverpage = pd.concat(objs=[historical_data["coverpage"], data["coverpage"]], ignore_index=True)
                updated_infotable = pd.concat(objs=[historical_data["infotable"], data["infotable"]], ignore_index=True)
                updated_merged = pd.concat(objs=[historical_data["merged"], data["merged"]], ignore_index=True)

                historical_data["submission"] = updated_submission
                historical_data["coverpage"] = updated_coverpage
                historical_data["infotable"] = updated_infotable
                historical_data["merged"] = updated_merged

            # This is to just download two zip files for now for testing
            if zip_files_downloaded >= 2:
                break

