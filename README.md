# Customer Retention & Revenue Intelligence
**Student:** AALIA IDRIS

An original academic analytics project using a generated retail customer/order dataset. It studies revenue patterns, repeat purchasing, category contribution and city-level performance.

## Project contents
- `data/orders.csv` — 5,200 synthetic order records
- `data/customers.csv` — 520 synthetic customer profiles
- `src/prepare_data.py` — cleaning and validation pipeline
- `src/schema.sql` — relational schema and sample analytical queries
- `app/streamlit_app.py` — interactive Streamlit dashboard
- `tests/test_pipeline.py` — basic automated checks
- `reports/` — output folder for cleaned data

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Run data preparation: `python src/prepare_data.py`
5. Launch dashboard: `streamlit run app/streamlit_app.py`
6. Run tests: `python -m unittest discover -s tests -v`

The dataset is synthetic. Values in the dashboard and report are derived from the included CSV files and are not real company results.
