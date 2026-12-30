# 👩‍💻**Project:** Pandas vs NVIDIA RAPIDS cuDF – GPU-Accelerated Data Analytics Benchmark


## 📌Project Overview  

Traditional data analytics workflows often rely on Pandas for data manipulation and processing. However, as datasets grow, CPU-based processing can become increasingly computationally expensive.

NVIDIA RAPIDS provides GPU-accelerated data science libraries designed to leverage parallel processing capabilities for faster data analytics.

This project explores the performance differences between Pandas and cuDF using the UCI Online Retail dataset, containing approximately 542,000 original transaction records.

Through a series of practical experiments, both libraries are evaluated across common data analytics operations, including data loading, cleaning, filtering, sorting, aggregation, joins and data reshaping.

The project also investigates how performance changes when the dataset is scaled to 1 million, 5 million and 10 million records.

## 🟢Project Objectives

The primary objectives are to:

- Compare CPU-based Pandas and GPU-accelerated cuDF.
- Evaluate execution time across different data manipulation operations.
- Investigate the impact of dataset size on processing performance.
- Examine memory consumption and GPU VRAM utilisation.
- Understand when GPU acceleration provides meaningful performance improvements.
- Explore the limitations of GPU computing on hardware with limited VRAM.
- Develop practical experience with NVIDIA RAPIDS and GPU-accelerated data analytics.

## ⚙️Technology Stack

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| Pandas | CPU-based data manipulation |
| NVIDIA RAPIDS cuDF | GPU-accelerated DataFrame processing |
| CuPy | GPU memory monitoring and CUDA synchronisation |
| NumPy | Numerical computations and validation |
| Matplotlib | Data visualisation and benchmarking charts |
| Jupyter Notebook | Interactive development and experimentation |
| NVIDIA CUDA | GPU computing infrastructure |

## 📊Dataset

**UCI Online Retail Dataset**

The project uses the Online Retail dataset from the UCI Machine Learning Repository.

The original dataset contains approximately 541,909 transaction records from a UK-based online retail business.

Some of its important attributes include:

| Column | Description |
|---|---|
| InvoiceNo | Transaction invoice number |
| StockCode | Product identification code |
| Description | Product description |
| Quantity | Quantity of products purchased or returned |
| InvoiceDate | Transaction date and time |
| UnitPrice | Unit selling price |
| CustomerID | Customer identification number |
| Country | Customer's country |


## 📁 Project Structure 

```text
pandas-cudf-benchmark
├── LICENSE
├── README.md
├── benchmarks
│   ├── cleaning_benchmark.csv
│   ├── filter_sort_benchmark.csv
│   ├── groupby_benchmark.csv
│   ├── join_benchmark.csv
│   ├── pivot_reshaping_benchmark.csv
│   └── scaling
│       ├── loading_results.csv
│       ├── memory_results.csv
│       ├── operation_results.csv
│       └── speedup_results.csv
├── benchmarks.ipynb
├── data
│   ├── processed
│   │   ├── sales_clean_cudf.csv
│   │   ├── sales_clean_pandas.csv
│   │   └── sales_transactions.csv
│   ├── raw
│   │   ├── Online Retail.xlsx
│   │   └── online-retail.zip
│   └── scaled
│       ├── sales_10m.csv
│       ├── sales_1m.csv
│       └── sales_5m.csv
├── environment.yaml
├── images
├── notebooks
│   ├── 01_dataset_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_filtering_benchmark.ipynb
│   ├── 04_groupby_aggregation_benchmark.ipynb
│   ├── 05_join_merge_benchmark.ipynb
│   ├── 06_pivot_benchmark.ipynb
│   ├── 07_dataset_scaling_benchmark.ipynb
│   ├── 08_complete_benchmark.ipynb
│   ├── dataset_creation.ipynb
│   └── sanity_check.ipynb
├── python-files
│   ├── data-preparation.py
│   └── gpu_check.py
├── requirements.txt
└── visualizations
    ├── average_transaction_value.png
    ├── country_filtering.png
    ├── crosstab.png
    ├── csv_loading_performance.png
    ├── data_type_conversion.png
    ├── date_parsing.png
    ├── date_range_filtering.png
    ├── descriptive_statistics.png
    ├── duplicate_removal.png
    ├── inner_join.png
    ├── left_join.png
    ├── melt_operation.png
    ├── memory_comparison.png
    ├── missing_value_detection.png
    ├── missing_value_removal.png
    ├── missing_value_replacement.png
    ├── monthly_revenue.png
    ├── multi_column_join.png
    ├── multi_column_sorting.png
    ├── multiple_aggregations.png
    ├── multiple_dataframe_joins.png
    ├── outer_join.png
    ├── pivot_operation.png
    ├── pivot_table.png
    ├── quantity_by_product.png
    ├── quantity_filtering.png
    ├── revenue_by_country.png
    ├── revenue_by_product.png
    ├── revenue_filtering.png
    ├── revenue_sorting.png
    ├── right_join.png
    ├── scaling
    │   ├── csv_loading_scaling.png
    │   ├── filtering_scaling.png
    │   ├── groupby_scaling.png
    │   ├── join_scaling.png
    │   ├── memory_comparison.png
    │   └── sorting_scaling.png
    ├── stack_operation.png
    └── unstack_operation.png
```
*Note: The structure above represents the intended project organisation. Individual output files are generated by the corresponding notebooks.*

## 🗝️ Key Findings

- At approximately 542,000 rows: Performance varies by operation. Neither Pandas nor cuDF consistently wins.
- At 1 million and 5 million rows: cuDF performs better in my experiments, suggesting that GPU parallelism becomes increasingly beneficial as the workload grows.
- At 10 million rows: My benchmark's VRAM safety check prevented cuDF from loading the dataset.



### Performance Summary after scaling the original data
=============================================
DATASET: 1M
=============================================
Loading Pandas dataset...
Pandas DataFrame: 47.08 MB
Pandas Filtering: 0.0105s
Pandas Sorting: 0.1667s
Pandas GroupBy: 0.0235s
Pandas Join: 0.0685s
Estimated GPU memory requirement: 99.47 MB
Currently free GPU memory: 3293.30 MB
Loading cuDF dataset...
cuDF DataFrame: 38.32 MB
cuDF Filtering: 0.0084s
cuDF Sorting: 0.0396s
cuDF GroupBy: 0.0113s
cuDF Join: 0.0658s

=============================================
DATASET: 5M
=============================================
Loading Pandas dataset...
Pandas DataFrame: 47.08 MB
Pandas Filtering: 0.0094s
Pandas Sorting: 0.0889s
Pandas GroupBy: 0.0216s
Pandas Join: 0.0636s
Estimated GPU memory requirement: 99.47 MB
Currently free GPU memory: 3285.30 MB
Loading cuDF dataset...
cuDF DataFrame: 38.32 MB
cuDF Filtering: 0.0085s
cuDF Sorting: 0.0348s
cuDF GroupBy: 0.0090s
cuDF Join: 0.0397s

=============================================
DATASET: 10M
=============================================
Loading Pandas dataset...
Pandas DataFrame: 1172.47 MB
Pandas Filtering: 0.2042s
Pandas Sorting: 10.5190s
Pandas GroupBy: 0.3731s
Pandas Join: 1.6607s
Estimated GPU memory requirement: 2477.22 MB
Currently free GPU memory: 3285.30 MB
Skipping cuDF for 10M: insufficient estimated VRAM headroom.



- At 1M rows and 5M rows, cuDF was clearly faster than Pandas for operations such as filtering, sorting, GroupBy and joins
- But at 10M rows, cuDF reached a dead end due to the size of my GPU, but Pandas still carried on.
- The results are presnted as a table below:



<div align="center">

  <table>
    <thead>
      <tr>
        <th align="center">Dataset</th>
        <th align="center">Operation</th>
        <th align="center">Pandas (CPU)</th>
        <th align="center">cuDF (GPU)</th>
        <th align="center">GPU Speedup</th>
        <th align="center">Winner</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td align="center">10M</td>
        <td align="center">Filtering</td>
        <td align="center">0.2042s</td>
        <td align="center">N/A</td>
        <td align="center">N/A</td>
        <td align="center">Incomplete</td>
      </tr>
      <tr>
        <td align="center">10M</td>
        <td align="center">GroupBy</td>
        <td align="center">0.3731s</td>
        <td align="center">N/A</td>
        <td align="center">N/A</td>
        <td align="center">Incomplete</td>
      </tr>
      <tr>
        <td align="center">10M</td>
        <td align="center">Join</td>
        <td align="center">1.6607s</td>
        <td align="center">N/A</td>
        <td align="center">N/A</td>
        <td align="center">Incomplete</td>
      </tr>
      <tr>
        <td align="center">10M</td>
        <td align="center">Sorting</td>
        <td align="center">10.5190s</td>
        <td align="center">N/A</td>
        <td align="center">N/A</td>
        <td align="center">Incomplete</td>
      </tr>
      <tr>
        <td align="center">1M</td>
        <td align="center">Filtering</td>
        <td align="center">0.0105s</td>
        <td align="center">0.0084s</td>
        <td align="center">1.26x</td>
        <td align="center">cuDF</td>
      </tr>
      <tr>
        <td align="center">1M</td>
        <td align="center">GroupBy</td>
        <td align="center">0.0235s</td>
        <td align="center">0.0113s</td>
        <td align="center">2.07x</td>
        <td align="center">cuDF</td>
      </tr>
      <tr>
        <td align="center">1M</td>
        <td align="center">Join</td>
        <td align="center">0.0685s</td>
        <td align="center">0.0658s</td>
        <td align="center">1.04x</td>
        <td align="center">cuDF</td>
      </tr>
      <tr>
        <td align="center">1M</td>
        <td align="center">Sorting</td>
        <td align="center">0.1667s</td>
        <td align="center">0.0396s</td>
        <td align="center">4.21x</td>
        <td align="center">cuDF</td>
      </tr>
      <tr>
        <td align="center">5M</td>
        <td align="center">Filtering</td>
        <td align="center">0.0094s</td>
        <td align="center">0.0085s</td>
        <td align="center">1.10x</td>
        <td align="center">cuDF</td>
      </tr>
      <tr>
        <td align="center">5M</td>
        <td align="center">GroupBy</td>
        <td align="center">0.0216s</td>
        <td align="center">0.0090s</td>
        <td align="center">2.40x</td>
        <td align="center">cuDF</td>
      </tr>
      <tr>
        <td align="center">5M</td>
        <td align="center">Join</td>
        <td align="center">0.0636s</td>
        <td align="center">0.0397s</td>
        <td align="center">1.60x</td>
        <td align="center">cuDF</td>
      </tr>
      <tr>
        <td align="center">5M</td>
        <td align="center">Sorting</td>
        <td align="center">0.0889s</td>
        <td align="center">0.0348s</td>
        <td align="center">2.56x</td>
        <td align="center">cuDF</td>
      </tr>
    </tbody>
  </table>

</div>

A few observations worth highlighting based on the benchmark results:
- 1M rows: cuDF wins all four operations.
- 5M rows: cuDF also wins all four operations.
- 10M rows: cuDF did not return results, so no performance comparison can be established.

Best observed result:
 4.21x speedup for sorting at 1M rows.

- The memory limit is illustrated below:

![alt text](memory_comparison.png)


**Benchmarking considerations:**

- CSV loading and data processing were measured separately.
- GPU-to-CPU result transfer was excluded from the operation benchmarks.
- GPU synchronisation was used to account for asynchronous CUDA execution.
- DataFrame memory estimates were distinguished from total physical GPU memory consumption.
- Both libraries were tested using equivalent datasets and comparable operations.

## Conclusion

This project provided practical experience comparing traditional CPU-based data processing with GPU-accelerated analytics using NVIDIA RAPIDS cuDF.

The experiments demonstrated that performance depends on several factors, including operation complexity, dataset size, memory allocation and hardware capacity.

While cuDF demonstrated performance advantages on the larger datasets successfully benchmarked, the 10-million-row experiment highlighted the importance of GPU memory management and the limitations imposed by available hardware resources.

Ultimately, the project reinforces an important principle in modern data engineering and analytics:

**The best processing framework is not necessarily the one with the fastest theoretical performance, but the one that delivers efficient, reliable execution for the workload and hardware available.**

## 👟Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/ibikunleg/pandas-cudf-benchmark.git

cd pandas-cudf-benchmark
```

### 2. Activate your Python environment

Activate the RAPIDS environment in which cuDF and CuPy are installed.

For example, if using a Conda environment:

```bash
conda activate gpu-rapids-practice
```

### 3. Install supporting dependencies

```bash
pip install pandas numpy matplotlib openpyxl jupyterlab
```

Install NVIDIA RAPIDS and CuPy using the appropriate installation instructions for your CUDA and Python versions:

https://docs.rapids.ai/install/

### 4. Launch JupyterLab

```bash
jupyter lab
```

Open the notebooks directory and execute the experiments sequentially.

**Note:** The original dataset and generated benchmark datasets may need to be downloaded or regenerated separately.


## ⚠️ Limitations and Future Improvements

Although the project demonstrates the practical benefits and limitations of GPU-accelerated data analytics, there are opportunities for further investigation.

Potential improvements include:

- Implementing chunked cuDF processing for datasets that exceed available GPU memory.
- Exploring NVIDIA RAPIDS Memory Manager (RMM).
- Investigating out-of-core GPU data processing.
- Comparing performance across GPUs with different VRAM capacities.
- Exploring `cudf.pandas` for a more Pandas-compatible GPU workflow.
- Investigating distributed GPU processing using Dask-cuDF.
- Extending experiments to larger datasets and more complex analytical workloads.
- Profiling GPU execution with NVIDIA Nsight Systems.



## References
Chen., D. (2015). Online Retail [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432C5BW33

---
## 👨‍💻 Author: [Ibikunle Gabriel]  

**GitHub**: [GitHub Profile](https://github.com/Ibikunleg/)  
**LinkedIn**: [Linkedin](https://linkedin.com/in/ibikunle-gabriel)  
**Email**: ibikunlesgabriel@gmail.com  


If you find this project useful, consider giving the repository a ⭐ on GitHub.


