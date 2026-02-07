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


#Check Statistical Summary of the dataset
numerical_summary = loan_data.describe().transpose()

palette = sns.color_palette("viridis", as_cmap=True)

numerical_summary.style.background_gradient(cmap=palette)


#Check missing data in each column
missing_data = loan_data.isnull().sum()

#Display the columns with missing data
missing_data = missing_data[missing_data > 0]
missing_data

#Ensure Data Quality
loan_data.info()


#Exploratory Data Analysis (EDA)
non_boolean_numerical_features = ['int.rate', 'installment', 'log.annual.inc', 'dti', 'fico', 
                                  'days.with.cr.line', 'revol.bal', 'revol.util', 'inq.last.6mths', 
                                  'delinq.2yrs', 'pub.rec']
boolean_numeric_features = ['credit.policy', 'not.fully.paid']

for column in non_boolean_numerical_features:
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 4))

    # Histogram
    sns.histplot(loan_data[column], bins=30, color='skyblue', ax=ax1)
    ax1.set_title(f'Distribution of {column}')
    ax1.set_ylabel('Frequency')

    # Boxplot
    sns.boxplot(x=loan_data[column], color='lightgreen', ax=ax2)
    ax2.set_title(f'Boxplot of {column}')

    # Log transform (if applicable)
    if loan_data[column].skew() > 1 and (loan_data[column] >= 0).all():
        log_data = np.log1p(loan_data[column])
        sns.histplot(log_data, bins=30, color='orange', ax=ax3)
        ax3.set_title(f'Log-transformed Distribution of {column}')
    else:
        ax3.set_title('Log transform not necessary')
        ax3.axis('off')

    plt.tight_layout()
    plt.show()

#Interrelation between features

# Calculate the correlation matrix for non-boolean numerical features
corr_matrix = loan_data[non_boolean_numerical_features].corr()

# Set up the matplotlib figure
plt.figure(figsize=(12, 10))

# Generate a custom diverging colormap
cmap = sns.diverging_palette(230, 20, as_cmap=True)

# Draw the heatmap with the mask and correct aspect ratio
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap=cmap, center=0,
            square=True, linewidths=.5, cbar_kws={"shrink": .5})

plt.title('Correlation Matrix for Non-Boolean Numerical Features', fontsize=16)
plt.show()