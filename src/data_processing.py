import pandas as pd
import data_validation

def merge_dataframes(on, *dataframes):
    merged_result = dataframes[0]

    for i in range(1, len(dataframes)):
        merged_result = pd.merge(left=merged_result,
                                 right=dataframes[i],
                                 on=on,
                                 how="inner",
                                 validate="one_to_many")

    return merged_result

def relavant_tsvs_to_dataframes(data_folder_path):
    dataframes_to_return = {}
    
    # Turn the extracted data files (.tsv) into dataframes
    submission_data_file = pd.read_csv(f"{data_folder_path}/SUBMISSION.tsv", sep='\t', dtype=str)
    data_validation.peek_into_dataframe(submission_data_file)

    coverpage_data_file = pd.read_csv(f"{data_folder_path}/COVERPAGE.tsv", sep='\t', dtype=str)
    data_validation.peek_into_dataframe(coverpage_data_file)
    
    infotable_data_file = pd.read_csv(f"{data_folder_path}/INFOTABLE.tsv", sep='\t', dtype=str)
    data_validation.peek_into_dataframe(infotable_data_file) # This seems like a bigger dataframe so it took longer than the prev two dataframes to load

    # Try to merge the dataframes together
    # TODO: Should we worry about overlapping columns?
    # TODO: What kind of join/merge shoud we do?

    """ For now (we can change it later) we're trying an inner join type of merge, in that if we're going to
        have rows, we should prob have data in those rows instead of just a NaN or smth that might otherwise
        be a little complex to extract some type of data from. Although ACCESSION_NUMBERS with no subsequent
        data may or may not be interesting as well """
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

    merged_data = merge_dataframes("ACCESSION_NUMBER", submission_data_file, coverpage_data_file, infotable_data_file)

    # Return the data dataframes in a big dictionary in case we want to access any of them individually
    dataframes_to_return["submission"] = submission_data_file
    dataframes_to_return["coverpage"] = coverpage_data_file
    dataframes_to_return["infotable"] = infotable_data_file
    # dataframes_to_return["merged"] = submission_coverpage_infotable_data_file
    dataframes_to_return["merged"] = merged_data
    return dataframes_to_return

