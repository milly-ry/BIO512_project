#import the pca module and other packages
#These packages need to be installed in the environment in order to run
#pca is not a standard package and might need to be downloaded
import pandas as pd
import numpy as np
from pca import pca
import matplotlib.pyplot as plt

#Make the data into a pandas dataframe for easier analasis and plotting
#OBS! Dont know if data is tab seperated ...
count = pd.read_csv("data/counts.tsv", sep = "\t", index_col=0)
# Load the metadata, tab separated
#OBS! dont know how metadata would look or if this file exists... Also dont know which column would represent condition, genes, sample ID etc..
metadata = pd.read_csv("data/metadata.txt", sep = "\t", index_col=0)

#chose a 2 pca components to make a 2D graph
model = pca(n_components=2)


#we do not have access to the raw RNA-seq count data, but it is likely that there are 0-values for genes that need to be filtered.
count_PCA = count[count.sum(axis=1) > 0]

#Depending on the format of the data it should be altered to have the condition (ASD vs control) as column 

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