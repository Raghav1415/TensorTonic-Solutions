import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    cdf = 0
    pmf =0
    for i in range(0,k+1):
        if(i==k):
            pmf = (math.exp(-lam) * (lam**i))/math.factorial(i)
        cdf += (math.exp(-lam) * (lam**i))/math.factorial(i)

    return {
        "pmf" : pmf,
        "cdf" : cdf
    }