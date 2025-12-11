import geopandas as gpd
import pandas as pd
import numpy as np
import seaborn as sns 
import matplotlib.pyplot as plt

# useful to calculate the OLS linear regression
import statsmodels 

# useful to get fast distance calculation, 
# see https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.BallTree.html
from sklearn.neighbors import BallTree 

# useful to access functions like median, mean or std 
from scipy import stats 

# useful to get map background but hard to install... You can skip it
import contextily as cx
new_gdf = gpd.read_parquet('td2-anjuke.pqt')
new_gdf.head()