import pandas as pd
import utils

def peek_into_dataframe(dataframe):
    if dataframe is None:
        utils.print_debug("dataframe in peek_into_dataframe() is None")
        return
    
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

def display_historical_data_memory_usage(historical_data):
    BYTES_PER_MEGABYTE = 1_048_576
    total_memory_megabytes = 0

    utils.print_debug("Memory Usage of Historical Data:")
    for dataframe_name, dataframe_object in historical_data:
        if dataframe_object is None:
            print(f"\t{dataframe_name}: 0 MB")
            continue

        memory_usage_bytes = dataframe_object.memory_usage(index=True, deep=True)
        memory_usage_megabytes = round(memory_usage_bytes / BYTES_PER_MEGABYTE, 2)

        print(f"\t{dataframe_name}: {memory_usage_megabytes} MB")
        total_memory_megabytes += memory_usage_megabytes

    print(f"\tTotal memory usage: {total_memory_megabytes} MB")
