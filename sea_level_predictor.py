import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')


    # Create scatter plot
    fig, ax = plt.subplots()
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])


    # Create first line of best fit
    result = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x1 = np.arange(df['Year'].min(), 2051)
    y1 = result.slope * x1 + result.intercept

    ax.plot(x1, y1, 'red')

    # Create second line of best fit
    recent_df = df[df['Year'] >= 2000]

    result2 = linregress(
        recent_df['Year'],
        recent_df['CSIRO Adjusted Sea Level']
    )
    x2 = np.arange(2000, 2051)
    y2 = result2.slope * x2 + result2.intercept

    ax.plot(x2, y2, 'green')

    # Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()