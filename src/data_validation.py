import pandas as pd

def peek_into_dataframe(dataframe):
    print(dataframe.head())
    print(dataframe.columns.to_list())

def count_duplicate_accession_numbers(submission: pd.DataFrame, coverpage: pd.DataFrame, infotable: pd.DataFrame, merged: pd.DataFrame=None):
    duplicated_accession_numbers_in_submission = submission["ACCESSION_NUMBER"].duplicated().sum()
    duplicated_accession_numbers_in_coverpage = coverpage["ACCESSION_NUMBER"].duplicated().sum()
    duplicated_accession_numbers_in_infotable = infotable["ACCESSION_NUMBER"].duplicated().sum()
    duplicated_accession_numbers_in_merged = None

    print(f"Duplicate accession numbers in SUBMISSION.tsv: {duplicated_accession_numbers_in_submission}")
    print(f"Duplicate accession numbers in COVERPAGE.tsv: {duplicated_accession_numbers_in_coverpage}")
    print(f"Duplicate accession numbers in INFOTABLE.tsv: {duplicated_accession_numbers_in_infotable}")

    if merged is not None:
        duplicated_accession_numbers_in_merged = merged["ACCESSION_NUMBER"].duplicated().sum()
        print(f"Duplicate accession numbers in the merged dataframe: {duplicated_accession_numbers_in_merged}")

