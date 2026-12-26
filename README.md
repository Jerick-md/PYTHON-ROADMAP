# Python Roadmap: Data Science to Data Engineering

A lesson-by-lesson learning plan that takes you from zero Python to building data science models and production-style data pipelines. Every lesson ends with a hands-on project.

- **30 lessons, 30 projects**
- **About 31 weeks** at 8-10 hours per week
- Phases 1 and 2 are shared. After Phase 2, do Phase 3 (data science) and Phase 4 (data engineering) in whichever order fits your target role.

See `Python_DS_to_DE_Roadmap.pdf` for the printable version.

---

## How to Use This Repo

1. Study the topics for a lesson.
2. Build the project **before** moving on. Projects matter more than finishing videos or books.
3. Put each project in its own folder with a short README (what it does, how to run it, what you learned).
4. Tick the box below when a lesson is done.

**Weekly rhythm:** learn 3 days, build 2 days, review and write notes 1 day, rest 1 day.

---

## Suggested Folder Structure

```
.
├── phase1-python-foundations/
│   ├── 01-tip-splitter/
│   ├── 02-guessing-game/
│   └── ...
├── phase2-core-data-skills/
├── phase3-data-science/
├── phase4-data-engineering/
├── notes/
└── README.md
```

---

## Phase 1: Python Foundations (Weeks 1-5)

Learn to think in code and write small, working programs.

- [X] **1. Setup and Python Basics**: variables, data types, operators, input/output, f-strings
  - Project: **Tip and Bill Splitter** (CLI app)
- [X] **2. Control Flow**: if/elif/else, for and while loops, break/continue
  - Project: **Number Guessing Game** plus your own FizzBuzz variation
- [X] **3. Data Structures**: lists, tuples, dicts, sets, comprehensions, sorting
  - Project: **Contact Book** (add, search, update, delete)
- [X] **4. Functions and Modules**: arguments, return values, scope, lambda, standard library
  - Project: **Text Analyzer** (word count, top words, longest word)
- [ ] **5. Files and Error Handling**: CSV, JSON, try/except/finally, `with`
  - Project: **Expense Tracker** saved to CSV, with totals per category and month
- [ ] **6. OOP and Environments**: classes, inheritance, dunder methods, venv, pip
  - Project: **Library Management System** with Book and Member classes

## Phase 2: Core Data Skills (Weeks 6-11)

The toolkit used in every data job.

- [ ] **7. Git, GitHub and the Command Line**: terminal basics, commit/push, branches, README files
  - Project: **Portfolio Repo** publishing all Phase 1 projects
- [ ] **8. NumPy**: arrays, indexing, broadcasting, vectorized operations
  - Project: **Grade Analyzer** (mean, median, std, rankings, curving)
- [ ] **9. pandas I (Loading and Cleaning)**: DataFrames, missing values, duplicates, dtypes
  - Project: **Clean a messy real dataset** (e.g. Titanic or NYC 311) with a cleaning log
- [ ] **10. pandas II (Transforming Data)**: filtering, groupby, merge, pivot, datetime
  - Project: **Sales Analysis Report** (top products, monthly trends, best regions)
- [ ] **11. Data Visualization**: Matplotlib, Seaborn, choosing the right chart
  - Project: **Notebook with 8+ charts** answering 3 business questions
- [ ] **12. SQL for Data Work**: JOINs, GROUP BY, CTEs, window functions
  - Project: **Chinook database analysis** (top customers, revenue by country, running totals)

## Phase 3: Data Science Track (Weeks 12-19)

From describing data to predicting with it.

- [ ] **13. Statistics Essentials**: distributions, correlation, confidence intervals, hypothesis tests
  - Project: **A/B Test Analysis** with a written conclusion
- [ ] **14. Exploratory Data Analysis**: outliers, skew, feature relationships
  - Project: **Full EDA report** on a housing dataset
- [ ] **15. Regression with scikit-learn**: train/test split, linear regression, MAE/RMSE/R-squared
  - Project: **House Price Predictor**
- [ ] **16. Classification**: logistic regression, trees, random forests, precision/recall, ROC-AUC
  - Project: **Customer Churn Predictor**
- [ ] **17. Feature Engineering and Tuning**: encoding, scaling, pipelines, cross-validation, grid search
  - Project: **Improve the churn model** and document every experiment
- [ ] **18. Unsupervised Learning**: K-means, hierarchical clustering, PCA
  - Project: **Customer Segmentation** with a marketing idea per segment
- [ ] **19. Data Science Capstone**: question, data, model, evaluation, communication
  - Project: **Your own dataset**, a Streamlit app and a written case study

## Phase 4: Data Engineering Track (Weeks 20-31)

Build reliable, automated systems that move and shape data at scale.

- [ ] **20. Clean Code and Testing**: packaging, type hints, pytest, logging, config
  - Project: **Refactor an earlier project** into a tested Python package
- [ ] **21. APIs and Web Scraping**: REST, requests, pagination, BeautifulSoup
  - Project: **Data Collector** pulling daily weather or crypto prices
- [ ] **22. Databases and Data Modeling**: PostgreSQL, SQLAlchemy, normalization, star schema
  - Project: **Star schema** for an e-commerce dataset
- [ ] **23. Building ETL Pipelines**: idempotency, incremental loads, validation
  - Project: **Pipeline v1** (API to cleaned data to PostgreSQL)
- [ ] **24. Linux and Docker**: shell scripting, cron, Dockerfile, docker-compose
  - Project: **Dockerize Pipeline v1** with Postgres
- [ ] **25. Workflow Orchestration with Airflow**: DAGs, scheduling, retries, monitoring
  - Project: **Daily Airflow DAG** with retries and failure alerts
- [ ] **26. PySpark and File Formats**: Spark DataFrames, partitioning, Parquet
  - Project: **Multi-million-row dataset** written as partitioned Parquet
- [ ] **27. Cloud and Data Warehouses**: object storage, IAM, BigQuery or Snowflake
  - Project: **Load pipeline output into a cloud warehouse** and query it
- [ ] **28. Transformations with dbt**: models, staging/marts, tests, lineage
  - Project: **Staging and mart models** with data tests
- [ ] **29. Streaming with Kafka (optional)**: producers, consumers, topics, partitions
  - Project: **Simulated event stream** with a consumer that aggregates in near real time
- [ ] **30. Data Engineering Capstone**: ingestion, orchestration, storage, transformation, serving
  - Project: **End-to-end cloud pipeline** (API to lake to warehouse to dbt to dashboard, orchestrated by Airflow)

---

## Resources

| Topic | Resource |
|---|---|
| Python basics | *Automate the Boring Stuff with Python* (free online), CS50P |
| pandas, SQL, ML | Kaggle Learn micro-courses, *Python for Data Analysis* by Wes McKinney |
| SQL practice | SQLBolt, StrataScratch, LeetCode database problems |
| Statistics | StatQuest on YouTube, *Think Stats* (free book) |
| Machine learning | scikit-learn user guide, *Hands-On Machine Learning* by Aurelien Geron |
| Data engineering | DataTalksClub Data Engineering Zoomcamp, *Fundamentals of Data Engineering* by Reis and Housley |
| Datasets | Kaggle Datasets, Google Dataset Search |

---

## Progress Log

| **Date**   | **Lesson**   | **Topics**              |
| ---------- | ------------ | ---------------------- |
| 20/12/2026 | Basic Python | Introduction to Python |
| 21/12/2026 | Control Flow |loops, conditionals, nested loops, break ann continue |
| 22/12/2026 | Data Structures | List, Tuple, Set, Dictionary |
| 23/12/2026 | Data Structures | List Comprehension, Contact-Book |
| 26/12/2026 | Functions and Modules | Function, scope, return type, module libreries, Text-Analyzer |

---

## Tips

- Stuck for more than an hour? Search the error, read the docs, then ask for help.
- Commit often with clear messages.
- Finishing the projects matters more than hitting the dates. Adjust the pace to your schedule.
