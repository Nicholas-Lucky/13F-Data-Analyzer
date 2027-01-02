import pandas as pd
import utils

def peek_into_dataframe(dataframe):
    if dataframe is None:
        utils.print_debug("dataframe in peek_into_dataframe() is None")
        return
    
    print(dataframe.head())
    print(dataframe.columns.to_list())

def count_duplicate_accession_numbers(historical_data):
    for dataframe_name in historical_data:
        if historical_data[dataframe_name] is None:
            print(f"Duplicate accession numbers in {dataframe_name}: 0 ({dataframe_name} is None)")
            continue

        duplicated_accession_numbers = historical_data[dataframe_name]["ACCESSION_NUMBER"].duplicated().sum()
        print(f"Duplicate accession numbers in {dataframe_name}: {duplicated_accession_numbers}")

def display_historical_data_memory_usage(historical_data):
    BYTES_PER_MEGABYTE = 1_048_576
    total_memory_megabytes = 0

    utils.print_debug("Memory Usage of Historical Data:")
    for dataframe_name in historical_data:
        if historical_data[dataframe_name] is None:
            print(f"\t{dataframe_name}: 0 MB")
            continue

        memory_usage_bytes = historical_data[dataframe_name].memory_usage(index=True, deep=True).sum()
        memory_usage_megabytes = round(memory_usage_bytes / BYTES_PER_MEGABYTE, 2)

        print(f"\t{dataframe_name}: {memory_usage_megabytes} MB")
        total_memory_megabytes += memory_usage_megabytes

    print(f"\tTotal memory usage: {total_memory_megabytes} MB")

def display_historical_data_memory_usage_by_item(historical_data, top_how_many=None):
    utils.print_debug("Memory Usage of Historical Data by Item:")
    for dataframe_name in historical_data:
        if historical_data[dataframe_name] is None:
            print(f"\t{dataframe_name}: 0 MB")
            continue

        memory_usage = historical_data[dataframe_name].memory_usage(index=True, deep=True)
        
        if top_how_many is not None and top_how_many > 0:
            print(f"\t{dataframe_name}: {memory_usage.nlargest(top_how_many)}")
            continue

        print(f"\t{dataframe_name}: {memory_usage.sort_values()}")

def display_historical_data_dataframe_shapes(historical_data):
    utils.print_debug("Shape of Historical Data Dataframes:")
    for dataframe_name in historical_data:
        if historical_data[dataframe_name] is None:
            print(f"\t{dataframe_name}: is None")
            continue

        print(f"\t{dataframe_name}: {historical_data[dataframe_name].shape}")

def display_historical_data_dataframe_column_datatypes(historical_data):
    utils.print_debug("Historical Data Dataframe Column Datatypes:")
    for dataframe_name in historical_data:
        if historical_data[dataframe_name] is None:
            print(f"\t{dataframe_name}: is None")
            continue

        print(f"\t{dataframe_name}: {historical_data[dataframe_name].dtypes}")

# High-level function to call some of the above testing functions for the historical data
# (for abstraction, remove if this is unnecessary)
def debug_historical_data(historical_data):
    peek_into_dataframe(historical_data["merged"])

    display_historical_data_memory_usage(historical_data)
    display_historical_data_memory_usage_by_item(historical_data)
    
    count_duplicate_accession_numbers(historical_data)
    
    display_historical_data_dataframe_shapes(historical_data)
    display_historical_data_dataframe_column_datatypes(historical_data)

