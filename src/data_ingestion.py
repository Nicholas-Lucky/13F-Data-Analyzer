from urllib.request import urlopen, Request
from urllib.parse import urljoin
from bs4 import BeautifulSoup

from gzip import decompress
import requests
import zipfile
import io

from time import sleep
import pandas as pd

def print_debug(s):
    print(f"DEBUG: {s}")

def request_break():
    print_debug("request_break called")

    MAX_ACCESS_RATE_PER_SECOND = 10
    EXTRA_BUFFER_TIME = 0.1
    request_buffer_time_in_seconds = (1 / MAX_ACCESS_RATE_PER_SECOND) + EXTRA_BUFFER_TIME

    sleep(request_buffer_time_in_seconds)

# TODO: Work on turning the main() function into this function (excluding the part of making the pandas dataframes part that is for data_processing.py)

def main():
    url = "https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate",
        "Connection": "keep-alive",
        "Host": "www.sec.gov"
    }

    request = Request(url, headers=headers)
    page = urlopen(request)

    # In headers we set "Accept-Encoding" to gzip, so we need to decompress the gzip that we get back I think
    html = decompress(page.read())
    
    soup = BeautifulSoup(html, "html.parser")

    text = soup.get_text()
    # print_debug(text)
    
    # Source: https://stackoverflow.com/questions/70120185/using-beautiful-soup-to-log-in-web-page-and-download-multiple-zip-files
    # I guess the idea is that zip files are presented as links, which makes sense
    DATA_FOLDER = "automated_extracted_test_data"

    for link in soup.find_all("a"):
        # print_debug(link["href"])
        # print_debug(link["href"][-4:])

        if link["href"][-4:] == ".zip":
            # print_debug(link["href"][-4:])
            # print_debug(link["href"])
            print_debug("got here, before downloading a zip file")

            download_url = urljoin(url, link["href"])
            zip_file_response = requests.get(url=download_url, headers=headers)
            content = zip_file_response.content

            print_debug("got here, after maybe downloading a zip file")

            with zipfile.ZipFile(io.BytesIO(content)) as zf:
                zf.extractall(DATA_FOLDER)

            print_debug("got here, after extracting the zip file into another folder")

            # Don't make too many requests too quickly
            request_break()

            # This is to just download one zip file for now for testing
            break

    # Turn the extracted data files (.tsv) into dataframes
    submission_data_file = pd.read_csv(f"{DATA_FOLDER}/SUBMISSION.tsv", sep='\t', dtype=str)
    print(submission_data_file.head())
    print(submission_data_file.columns.to_list())

    coverpage_data_file = pd.read_csv(f"{DATA_FOLDER}/COVERPAGE.tsv", sep='\t', dtype=str)
    print(coverpage_data_file.head())
    print(coverpage_data_file.columns.to_list())
    
    infotable_data_file = pd.read_csv(f"{DATA_FOLDER}/INFOTABLE.tsv", sep='\t', dtype=str)
    print(infotable_data_file.head())  # This seems like a bigger dataframe so it took longer than the prev two dataframes to load
    print(infotable_data_file.columns.to_list())

    # Try to merge the dataframes together
    # TODO: Should we worry about overlapping columns?
    # TODO: What kind of join/merge shoud we do?

    """ For now (we can change it later) we're trying an inner join type of merge, in that if we're going to
        have rows, we should prob have data in those rows instead of just a NaN or smth that might otherwise
        be a little complex to extract some type of data from. Although ACCESSION_NUMBERS with no subsequent
        data may or may not be interesting as well """
    submission_coverpage_data_file = pd.merge(left=submission_data_file,
                                              right=coverpage_data_file,
                                              on="ACCESSION_NUMBER",
                                              how="inner",
                                              validate="one_to_one")

    submission_coverpage_infotable_data_file = pd.merge(left=submission_coverpage_data_file,
                                                        right=infotable_data_file,
                                                        on="ACCESSION_NUMBER",
                                                        how="inner",
                                                        validate="one_to_many")
    
    print(submission_coverpage_infotable_data_file.head())
    print(submission_coverpage_infotable_data_file.columns.to_list())

main()

