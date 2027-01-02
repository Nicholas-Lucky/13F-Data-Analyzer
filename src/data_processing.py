import pandas as pd
import data_validation
import utils

def consolidate_historical_data(historical_data, submissions, coverpages, infotables, also_return_merged=False):
    historical_data["submission"] = pd.concat(objs=submissions, ignore_index=True)
    utils.print_debug("submisions concatenated into historical_data")

    historical_data["coverpage"] = pd.concat(objs=coverpages, ignore_index=True)
    utils.print_debug("coverpages concatenated into historical_data")

    historical_data["infotable"] = pd.concat(objs=infotables, ignore_index=True)
    set_infotable_number_columns_datatype(historical_data)
    utils.print_debug("infotables concatenated into historical_data")

    """ In case we don't actually need to merge the entire historical data dataframes
        (could be wrong) if we can only use the submission, coverpage, and infotable
        dataframes and not the merged dataframe, we could essentially save half of
        the memory use vs if we also had the merged dataframe"""
    
    historical_data["merged"] = None
    if also_return_merged:
        historical_data["merged"] = merge_dataframes_horizontally_hardcoded(on="ACCESSION_NUMBER",
                                                                            submission=historical_data["submission"],
                                                                            coverpage=historical_data["coverpage"],
                                                                            infotable=historical_data["infotable"])
        utils.print_debug("concatenated submission, coverpage, and infotable dataframes merged and stored into historical_data")

# Currently hardcoded with the assumption that the parameters will be the dataframes for SUBMISSION.tsv, COVERPAGE.tsv, and INFOPAGE.tsv
def merge_dataframes_horizontally_hardcoded(on, submission, coverpage, infotable):
    """ For now (we can change it later) we're trying an inner join type of merge, in that if we're going to
        have rows, we should prob have data in those rows instead of just a NaN or smth that might otherwise
        be a little complex to extract some type of data from. Although ACCESSION_NUMBERS with no subsequent
        data may or may not be interesting as well """

    """ Try to merge the dataframes together; starting with submission and coverpage, and then that merged
        result with infotable. The idea is that submission and coverpage need to be merged with a one-to-one
        relationship because the rows in COVERPAGE.tsv only have one accession number that would correspond
        to a one row in SUBMISSION.tsv with that same accession number. On the other hand, multiple rows in
        INFOTABLE.tsv can correspond to the same accession number, so when merging with infotable, we use a
        one-to-many relationship """

    """ TODO: See if there's a way to use the index and join methods instead to of the merge() function
              to make merging faster
              
              Current program time is 189.46 seconds

              Source: https://stackoverflow.com/questions/40860457/improve-pandas-merge-performance """
    
    # TODO: Should we worry about overlapping columns?
    # TODO: What kind of join/merge shoud we do?

    merged_result = pd.merge(left=submission,
                             right=coverpage,
                             on=on,
                             how="inner",
                             validate="one_to_one")

    merged_result = pd.merge(left=merged_result,
                             right=infotable,
                             on=on,
                             how="inner",
                             validate="one_to_many")

    return merged_result

def relavant_tsvs_to_dataframes(data_folder_path, chosen_data_columns={"submission": None, "coverpage": None, "infotable": None}, also_return_merged=False):
    dataframes_to_return = {}
    
    # Turn the extracted data files (.tsv) into dataframes
    submission_data_file = pd.read_csv(f"{data_folder_path}/SUBMISSION.tsv", sep='\t', dtype=str, usecols=chosen_data_columns["submission"])
    data_validation.peek_into_dataframe(submission_data_file)

    coverpage_data_file = pd.read_csv(f"{data_folder_path}/COVERPAGE.tsv", sep='\t', dtype=str, usecols=chosen_data_columns["coverpage"])
    data_validation.peek_into_dataframe(coverpage_data_file)
    
    infotable_data_file = pd.read_csv(f"{data_folder_path}/INFOTABLE.tsv", sep='\t', dtype=str, usecols=chosen_data_columns["infotable"])
    data_validation.peek_into_dataframe(infotable_data_file) # This seems like a bigger dataframe so it took longer than the prev two dataframes to load

    merged_data = None
    if also_return_merged:
        merged_data = merge_dataframes_horizontally_hardcoded(on="ACCESSION_NUMBER",
                                                              submission=submission_data_file,
                                                              coverpage=coverpage_data_file,
                                                              infotable=infotable_data_file)

    # Return the data dataframes in a big dictionary in case we want to access any of them individually
    dataframes_to_return["submission"] = submission_data_file
    dataframes_to_return["coverpage"] = coverpage_data_file
    dataframes_to_return["infotable"] = infotable_data_file
    dataframes_to_return["merged"] = merged_data
    return dataframes_to_return

def set_infotable_number_columns_datatype(historical_data, datatype_to_change_to="float64"):
    if historical_data["infotable"] is None:
        utils.print_debug("infotable in set_infotable_number_columns_datatype() call is None")
        return

    number_column_datatypes = {
        "VALUE": datatype_to_change_to,
        "SSHPRNAMT": datatype_to_change_to,
        "VOTING_AUTH_SOLE": datatype_to_change_to,
        "VOTING_AUTH_SHARED": datatype_to_change_to,
        "VOTING_AUTH_NONE": datatype_to_change_to
    }

    historical_data["infotable"] = historical_data["infotable"].astype(number_column_datatypes)
