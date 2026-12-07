def mean_diff(df1, df2):
    """Calculate the difference between the means of two columns or DataFrames of numbers
            
    Parameters
    ----
    df1: pandas DataFrame or list
        DataFrame of 1 column or list from which to calculate the mean of the values
    df2: pandas DataFrame or list
        DataFrame or 1 column or list from which to calculate the mean of the values
                
    Return
    ----
    Float
        Float of the difference in means between the two DataFrames or lists
    """
    data1 = df1.copy()
    data2 = df2.copy()
    meandiff = data1.mean() - data2.mean()
    return meandiff