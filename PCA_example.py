#import the pca module and other packages
#These packages need to be installed in the environment in order to run
#pca is not a standard package and might need to be downloaded
import pandas as pd
import numpy as np
from pca import pca
import matplotlib.pyplot as plt

#Make the data into a pandas dataframe for easier analasis and plotting
#OBS! This exampleis for  tab-seperated data
count = pd.read_csv("path/to/counts.tsv", sep = "\t", index_col=0)
# Load the metadata, tab separated
#OBS! In this example we load a metadata file which has information of sample-IDs and their disease or control status but this might differ per case
metadata = pd.read_csv("path/to/metadata.txt", sep = "\t", index_col=0)

#chose a 2 pca components to make a 2D graph
model = pca(n_components=2)

#we do not have access to the raw RNA-seq count data, but it is likely that there are 0-values for genes that need to be filtered out.
count_PCA = count[count.sum(axis=1) > 0]

#Depending on the format of the data it should be altered to have the condition (ASD vs control) as column
#OBS! in this case we make sure that the column titles of counts_PCA and index of metadat are both sample-IDs but this might be different if data is formated differently
count_PCA = count_PCA[metadata.index]
#Here we replace the column titles of count_PCA with the metadata category "Conditions", this assumes a "Conditions" category in metadata which might not exist. 
#The count_PCA.columns should be replaced with ASD/normal information 
count_PCA.columns = metadata["Conditions"]

#If data is not already normalized it should be log transformed, for exampe with numpy log1p function
count_PCA = np.log1p(count_PCA)

#To perform PCA we use model.fit_transform.
#Depending on the data format we might need to transpose thedata frame (change columns to rows and v.v.) using .T
results = model.fit_transform(count_PCA.T)

#We plot the top 2 main principal components using matplotlib
#2Dplot
fig, ax = plt.subplots(figsize=(10, 6))
model.scatter(ax=ax)
plt.show()