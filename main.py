import sys
sys.path.insert(0, "src")

import time
import data_ingestion
import utils

def get_chosen_data_columns():
    """
    Available Columns For:
        SUBMISSION.tsv: ['ACCESSION_NUMBER', 'FILING_DATE', 'SUBMISSIONTYPE', 'CIK', 'PERIODOFREPORT']

        COVERPAGE.tsv: ['ACCESSION_NUMBER', 'REPORTCALENDARORQUARTER', 'ISAMENDMENT', 'AMENDMENTNO',
                        'AMENDMENTTYPE', 'CONFDENIEDEXPIRED', 'DATEDENIEDEXPIRED', 'DATEREPORTED',
                        'REASONFORNONCONFIDENTIALITY', 'FILINGMANAGER_NAME', 'FILINGMANAGER_STREET1',
                        'FILINGMANAGER_STREET2', 'FILINGMANAGER_CITY', 'FILINGMANAGER_STATEORCOUNTRY',
                        'FILINGMANAGER_ZIPCODE', 'REPORTTYPE', 'FORM13FFILENUMBER', 'CRDNUMBER',
                        'SECFILENUMBER', 'PROVIDEINFOFORINSTRUCTION5', 'ADDITIONALINFORMATION']
        
        INFOTABLE.tsv: ['ACCESSION_NUMBER', 'INFOTABLE_SK', 'NAMEOFISSUER', 'TITLEOFCLASS', 'CUSIP',
                        'FIGI', 'VALUE', 'SSHPRNAMT', 'SSHPRNAMTTYPE', 'PUTCALL', 'INVESTMENTDISCRETION',
                        'OTHERMANAGER', 'VOTING_AUTH_SOLE', 'VOTING_AUTH_SHARED', 'VOTING_AUTH_NONE']
    """

    chosen_data_columns = {
        "submission": ['ACCESSION_NUMBER', 'FILING_DATE', 'SUBMISSIONTYPE', 'CIK', 'PERIODOFREPORT'],
        "coverpage": ['ACCESSION_NUMBER', 'REPORTCALENDARORQUARTER', 'ISAMENDMENT', 'AMENDMENTNO',
                      'AMENDMENTTYPE', 'DATEREPORTED', 'FILINGMANAGER_NAME', 'FILINGMANAGER_STATEORCOUNTRY',
                      'REPORTTYPE', 'FORM13FFILENUMBER', 'PROVIDEINFOFORINSTRUCTION5'],
        "infotable": ['ACCESSION_NUMBER', 'INFOTABLE_SK', 'NAMEOFISSUER', 'TITLEOFCLASS', 'CUSIP',
                      'FIGI', 'VALUE', 'SSHPRNAMT', 'SSHPRNAMTTYPE', 'PUTCALL', 'INVESTMENTDISCRETION',
                      'OTHERMANAGER', 'VOTING_AUTH_SOLE', 'VOTING_AUTH_SHARED', 'VOTING_AUTH_NONE']
    }

    return chosen_data_columns

def main():
    historical_data = data_ingestion.extract_13f_data(chosen_data_columns=get_chosen_data_columns())

# Time how long it takes for the code to execute (for testing speed and performance)
start_time = time.time()
main()
end_time = time.time()

program_execution_length_seconds = end_time - start_time
utils.print_debug(f"Program ran for {program_execution_length_seconds} seconds")

# Current program time:
# DEBUG: Program ran for 189.4630992412567 seconds
