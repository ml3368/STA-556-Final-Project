import pandas as pd
import numpy as np

def mean_diff(df1, df2):
    """Calculate the difference between the means of two columns or DataFrames of numbers
            
    Parameters
    ----
    df1: pandas DataFrame, list, or Numpy array
        DataFrame of 1 column, list, or Numpy array from which to calculate the mean of the values
    df2: pandas DataFrame or list
        DataFrame of 1 column, list, or Numpy array from which to calculate the mean of the values
                
    Return
    ----
    Float
        Float of the difference in means between the two DataFrames, lists, or arrays
    """
    meandiff = np.mean(df1) - np.mean(df2)
    return meandiff



def permtest(a, b, seed, n_perm = 10000):
    """Create the null distribution for a paired sign-flip permutation test

    Parameters
    ----
    a: Pandas Series
        Series of the values in group a
    b: Pandas Series
        Series of the values in group b
    n_perm: Int
        Number of resamples to take
    seed: Int
        Seed number to set for the random number generator
    
    Return
    ----
    Numpy Array
        Numpy Array of difference in means under the null distribution for a paired sign-flip permutation test
    """
    rng = np.random.default_rng(seed)
    diffs = b.to_numpy(float) - a.to_numpy(float)
    signs = rng.choice([-1,1], size = (n_perm, len(diffs)))
    null_paired_dist = (signs * diffs).mean(axis = 1)

    return null_paired_dist


def pval(null, obs, n_perm):
    """Calculate Monte Carlo permutation p_value of an observed statistic from a distribution

    Parameters
    ----
    null: Numpy array
        Numpy array of a given distribution
    obs: Float
        Observed statistic as a float
    n_perm: Int
        Number of resamples as an integer
    
    Return
    ----
    Float
        Calculated p_value as a float
    """
    p_value = (
    (1 + np.sum(null >= obs)) / (n_perm + 1)
    )
    return p_value