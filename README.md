# NHIA Community Analytics Dashboard

An interactive analytics dashboard for exploring **National Health Insurance Authority (NHIA)** community health data across Ghana's 16 regions.

Built with **Streamlit**, **Pandas**, and **Plotly**.

## Features

- **Overview** – National KPIs, enrollment trends, and claims volume at a glance
- **Enrollment** – Membership enrollment, coverage rates, and regional comparisons
- **Claims** – Claims submission/approval analysis, spend trends, and processing times
- **Utilization** – Health service visits, top diagnoses, and age-gender population pyramids
- **Facilities** – Interactive facility map, directory, and distribution charts

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Generate synthetic data (already included in data/)
python src/generate_data.py

# Launch the dashboard
streamlit run app.py
```

## Project Structure

```
├── app.py                  # Main Streamlit entry point
├── pages/
│   ├── 1_Overview.py       # National overview dashboard
│   ├── 2_Enrollment.py     # Enrollment & coverage analysis
│   ├── 3_Claims.py         # Claims analysis
│   ├── 4_Utilization.py    # Health service utilization
│   └── 5_Facilities.py     # Facility directory & map
├── src/
│   ├── analytics.py        # Core analytics functions
│   ├── data_loader.py      # Cached data loading
│   └── generate_data.py    # Synthetic data generator
├── data/
│   ├── enrollment.csv      # Monthly enrollment by district
│   ├── claims.csv          # Monthly claims by region/type
│   ├── utilization.csv     # Monthly utilization by demographics
│   └── facilities.csv      # Facility master data
├── .streamlit/
│   └── config.toml         # Streamlit theme configuration
└── requirements.txt
```

## Data

The dashboard uses **synthetic data** generated to mirror realistic NHIA patterns:

| Dataset | Records | Granularity |
|---------|---------|-------------|
| Enrollment | ~1,920 | Monthly × 80 districts |
| Claims | ~9,600 | Monthly × 16 regions × 5 facility types × 5 claim types |
| Utilization | ~61,440 | Monthly × 16 regions × 10 diagnoses × 8 age groups × 2 genders |
| Facilities | ~591 | One record per facility |

To regenerate data with a different seed or time range, edit and re-run `src/generate_data.py`.

## License

This project is for demonstration and educational purposes.
