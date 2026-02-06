# Credit Score Analysis

#Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

# Load the dataset
file_path =r"D:\AIML\Credit score\loan_data.csv"
loan_data = pd.read_csv(file_path)
loan_data.head()

#Check Summary of the dataset
numerical_summary = loan_data.describe().transpose()

palette = sns.color_palette("viridis", as_cmap=True)

numerical_summary.style.background_gradient(cmap=palette)