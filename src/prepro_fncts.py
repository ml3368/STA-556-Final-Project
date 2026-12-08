import pandas as pd
import numpy as np

def total_vis_check(df):
    """Validation check to see that the total visitors in a year actually equals the sum of the visitors per month

    Parameters
    ----
    df: pandas DataFrame
        DataFrame of data to validate

    Return
    ----
        Nothing unless there is an error, then an error message displays
    """
    data = df.copy()
    for i in range(1, len(data)):
        assert data.iloc[i,13] == data.iloc[i,1:13].sum(), f"Yearly total does not much monthly sum"


def rmv_commas(df):
    """Remove commas in numbers

    Parameters
    ----
    df: pandas DataFrame
        DataFrame of data to remove commas from
    
    Return
    ----
    DataFrame
        DataFrame with the commas removed from numbers
    """
    data = df.copy()
    for i in range(1,len(data.columns)):
        data.iloc[:,i] = data.iloc[:,i].str.replace(",","")
    return data


def col_to_int(df):
    """Change specified columns in DataFrame to type Int64
    
    Parameters
    ----
    df: pandas DataFrame
        DataFrame of data to change column types to Int64
        
    Return
    ----
    DataFrame
        DataFrame with the specified columns as type Int64
    """
    data = df.copy()
    cols = data.columns[1:14]
    for i in cols:
        data[i] = data[i].astype("Int64")
    return data


def rmv_na(df):
    """Remove rows with missing values in the Visitation column
        
    Parameters
    ----
    df: pandas DataFrame
        DataFrame of data to remove rows with missing values in Visitation column
            
    Return
    ----
    DataFrame
        DataFrame with only rows that have numerical values in the Visitation column
    """
    data = df.copy()
    data = data.loc[~(data["Visitation"].isna() == True)]
    return data


