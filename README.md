# Laptop Price Predictor

Streamlit app that estimates a laptop's price from its configuration.

## Model
- Random forest (300 trees) trained on the log of the price
- About 1,300 laptops (`laptop_data.csv`)
- R² of 0.88 on a 15% test split, on log price
- Training steps are in `laptoppricepredictor.ipynb`

## Inputs
Brand, type, RAM, weight, touchscreen, IPS, screen size, resolution, CPU, GPU and operating system.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

`scikit-learn` is pinned because the saved model (`pipe.pkl`) only loads with the version that created it.
