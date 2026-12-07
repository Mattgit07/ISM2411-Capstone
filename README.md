
# Supply Chain Shipment Analysis

## Video Presentation 

https://youtu.be/4hAmah7Bi-E 

## Project Overview

This project analyzes shipment data to evaluate carrier reliability, warehouse performance, transportation costs, and delivery trends. The goal is to identify operational inefficiencies and provide data-driven recommendations for supply chain management.

## Dataset

The original dataset contains 5,000 shipment records and 10 columns. After removing 40 duplicate records, the dataset contains 4,960 unique shipments.

The dataset includes shipment dates, warehouses, carriers, product categories, shipment quantities, order values, freight costs, and delivery times.

## Tools Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Visual Studio Code
- Git and GitHub

## Data Cleaning

The following steps were performed to improve data quality:

- Standardized column names.
- Removed 40 duplicate records.
- Corrected inconsistent carrier names and spelling errors.
- Converted currency values into numerical data.
- Converted shipment dates into datetime format.
- Replaced missing warehouse names with "Unknown."
- Flagged 26 questionable shipment quantities.
- Flagged 312 negative freight costs as potential freight credits.
- Excluded missing or questionable values from relevant calculations.

## Business Questions and Findings

### 1. Which carrier has the highest on-time delivery rate?

Coastal Express had the highest on-time delivery rate at 92.45%, while Gulf Parcel had the lowest at 61.74%.

![Carrier Performance](charts/carrier_performance.png)

### 2. Which warehouse has the longest average delivery delay?

Dallas had the longest average delivery delay at 0.74 days, while Atlanta had the shortest at 0.37 days.

![Warehouse Performance](charts/warehouse_performance.png)

### 3. Which carrier has the lowest average positive freight cost?

Gulf Parcel had the lowest average positive freight cost at $50.40 per shipment. Coastal Express had the highest at $89.32.

![Carrier Cost](charts/carrier_cost.png)

### 4. How does shipment quantity relate to freight cost?

The analysis of 4,624 shipments produced a correlation coefficient of 0.63, indicating a moderately strong positive relationship between shipment quantity and freight cost.

![Quantity vs. Cost](charts/quantity_vs_cost.png)

### 5. How does delivery performance change throughout the year?

June had the highest on-time delivery rate at 86.22%, while November had the lowest at 71.09%. Delivery performance declined significantly during the final two months of the year.

![Monthly Performance](charts/monthly_performance.png)

## Business Recommendations

- Consider Coastal Express for time-sensitive shipments.
- Evaluate Swift Line Freight as a potential balance between cost and reliability.
- Investigate the causes of longer delivery delays associated with Dallas.
- Explore shipment consolidation and freight cost per unit.
- Prepare additional transportation capacity ahead of potential peak-season demand.

## Limitations

The dataset contains 43 missing or unparsed shipment dates and 99 missing actual delivery durations. These records were excluded from relevant calculations. Negative freight costs were retained but excluded from positive freight cost comparisons.

Factors such as shipping distance, carrier capacity, and external disruptions were not available for analysis. Therefore, the findings demonstrate relationships rather than causation.

## How to Run

Install the required Python libraries:

    pip3 install pandas matplotlib seaborn

Run the analysis:

    python3 capstone.py

The program displays the analysis results in the terminal and generates five visualizations.

## Author

Matthew Cunningham

ISM 2411 - Capstone Project
