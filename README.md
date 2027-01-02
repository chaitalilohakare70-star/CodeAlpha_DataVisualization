# CodeAlpha Data Visualization 📊

## Internship Project – Data Analytics

### Project Overview

This project is completed as part of the **CodeAlpha Data Analytics Internship**.

The main objective of this project is to transform raw book dataset information into meaningful visualizations using Python libraries. These visualizations help understand book prices, ratings, and availability patterns.

The project uses a dataset containing 1,000 book records collected through the Web Scraping task.

### Objectives

- Analyze book prices and their distribution.
- Understand the distribution of book ratings.
- Explore the relationship between book prices and ratings.
- Analyze the availability of books.
- Create clear and informative data visualizations.

### Technologies and Libraries Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Visual Studio Code

### Dataset Information

The dataset contains the following columns:

| Column | Description |
|---|---|
| Book Name | Name of each book |
| Price | Price of the book |
| Rating | Customer rating from 1 to 5 |
| Availability | Stock availability status |

Total Records: 1,000 Books

### Data Visualizations

Four different visualizations were created:

**1. Book Price Distribution**

A histogram with a density curve to understand the distribution of book prices.

**2. Book Rating Distribution**

A count plot to display the number of books for each rating from 1 to 5.

**3. Book Price vs Rating**

A scatter plot to explore the relationship between book prices and ratings.

**4. Book Availability Analysis**

A count plot to visualize the availability status of books.

### Project Folder Structure

```text
CodeAlpha_DataVisualization/
│
├── books_data.csv
├── cleaned_books_data.csv
├── data_visualization.py
├── requirements.txt
├── README.md
│
└── visualizations/
    ├── book_price_distribution.png
    ├── book_rating_distribution.png
    ├── book_price_vs_rating.png
    └── book_availability.png
```

### Installation and Setup

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Open the project folder**

```bash
cd CodeAlpha_DataVisualization
```

**Step 3: Install the required libraries**

```bash
python -m pip install -r requirements.txt
```

**Step 4: Run the Python program**

```bash
python data_visualization.py
```

The generated visualization images will be saved in the `visualizations` folder.

### Key Learnings

- Understanding and processing CSV datasets using Pandas.
- Creating statistical visualizations using Matplotlib and Seaborn.
- Analyzing data distributions and patterns.
- Understanding the relationship between different dataset variables.
- Saving and organizing visualization outputs.

### Conclusion

This project demonstrates how Python data visualization libraries can transform raw datasets into meaningful graphical representations.

The four visualizations provide a clear overview of book prices, ratings, price-rating relationships, and availability.

Through this task, I gained practical experience in data analysis, visualization, and presenting data-driven insights.

### Internship Details

**Organization:** CodeAlpha

**Domain:** Data Analytics

**Task:** Task 3 – Data Visualization

**Tools:** Python, Pandas, Matplotlib, Seaborn

---

**Developed as part of the CodeAlpha Data Analytics Internship.**
