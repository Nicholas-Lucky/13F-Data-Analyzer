import pandas as pd
import data_validation
import utils

def consolidate_historical_data(historical_data, submissions, coverpages, infotables):
    # TODO: This is not tested yet, test it when you can
    historical_data["submission"] = pd.concat(objs=submissions, ignore_index=True)
    utils.print_debug("submisions concatenated into historical_data")

    historical_data["coverpage"] = pd.concat(objs=coverpages, ignore_index=True)
    utils.print_debug("coverpages concatenated into historical_data")

    historical_data["infotable"] = pd.concat(objs=infotables, ignore_index=True)
    utils.print_debug("infotables concatenated into historical_data")

    historical_data["merged"] = merge_dataframes_horizontally(on="ACCESSION_NUMBER",
                                                              dataframes_list=[historical_data["submission"],
                                                                               historical_data["coverpage"],
                                                                               historical_data["infotable"]])
    utils.print_debug("concatenated submission, coverpage, and infotable dataframes merged and stored into historical_data")

def merge_dataframes_horizontally(on, dataframes_list):
    if len(dataframes_list) == 0:
        raise IndexError("dataframes_list parameter in merge_dataframes() is of length 0")
    merged_result = dataframes_list[0]

    for i in range(1, len(dataframes_list)):
        # Try to merge the dataframes together
        # TODO: Should we worry about overlapping columns?
        # TODO: What kind of join/merge shoud we do?

        """ For now (we can change it later) we're trying an inner join type of merge, in that if we're going to
            have rows, we should prob have data in those rows instead of just a NaN or smth that might otherwise
            be a little complex to extract some type of data from. Although ACCESSION_NUMBERS with no subsequent
            data may or may not be interesting as well """
        merged_result = pd.merge(left=merged_result,
                                 right=dataframes_list[i],
                                 on=on,
                                 how="inner",
                                 validate="one_to_many")

    return merged_result

def relavant_tsvs_to_dataframes(data_folder_path, also_return_merged=False):
    dataframes_to_return = {}
    
    # Turn the extracted data files (.tsv) into dataframes
    submission_data_file = pd.read_csv(f"{data_folder_path}/SUBMISSION.tsv", sep='\t', dtype=str)
    data_validation.peek_into_dataframe(submission_data_file)

    coverpage_data_file = pd.read_csv(f"{data_folder_path}/COVERPAGE.tsv", sep='\t', dtype=str)
    data_validation.peek_into_dataframe(coverpage_data_file)
    
    infotable_data_file = pd.read_csv(f"{data_folder_path}/INFOTABLE.tsv", sep='\t', dtype=str)
    data_validation.peek_into_dataframe(infotable_data_file) # This seems like a bigger dataframe so it took longer than the prev two dataframes to load

    merged_data = None
    if also_return_merged:
        merged_data = merge_dataframes_horizontally(on="ACCESSION_NUMBER", dataframes_list=[submission_data_file, coverpage_data_file, infotable_data_file])
        
        # submission_coverpage_data_file = pd.merge(left=submission_data_file,
        #                                           right=coverpage_data_file,
        #                                           on="ACCESSION_NUMBER",
        #                                           how="inner",
        #                                           validate="one_to_one")

        # submission_coverpage_infotable_data_file = pd.merge(left=submission_coverpage_data_file,
        #                                                     right=infotable_data_file,
        #                                                     on="ACCESSION_NUMBER",
        #                                                     how="inner",
        #                                                     validate="one_to_many")

        # data_validation.peek_into_dataframe(submission_coverpage_infotable_data_file)

        # dataframes_to_return["merged"] = submission_coverpage_infotable_data_file


    # Return the data dataframes in a big dictionary in case we want to access any of them individually
    dataframes_to_return["submission"] = submission_data_file
    dataframes_to_return["coverpage"] = coverpage_data_file
    dataframes_to_return["infotable"] = infotable_data_file
    dataframes_to_return["merged"] = merged_data
    return dataframes_to_return

