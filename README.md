# Stock Market Analysis

Simple, reusable Python script for basic stock analysis and plotting (Close price, moving averages, Volume).

## Files
- `stock_analysis.py` — command-line script that reads a CSV and produces plots.

## Requirements
Install dependencies (preferably in a virtualenv):

```bash
pip install -r requirements.txt
```

## Usage
```bash
python stock_analysis.py --csv "path/to/reliance_1year_stock_data.csv" --out outputs --ma 10,20 --save
```
- `--csv` : required CSV file containing at least `Date`, `Close`, and `Volume` columns.
- `--ma` : comma-separated moving average windows (default `10`).
- `--save`: save plots to `--out` directory. Use `--show` to display interactively.

## Pushing to GitHub
If the repository is not initialized locally:

```bash
git init
git add .
git commit -m "Initial commit: stock market analysis"
git branch -M main
git remote add origin https://github.com/THARUN-RK/stock-market-analysis1.git
git push -u origin main
```

If a remote already exists and you need to set it:

```bash
git remote set-url origin https://github.com/THARUN-RK/stock-market-analysis1.git
git push -u origin main
```

## License
Add a license as appropriate for your project.
