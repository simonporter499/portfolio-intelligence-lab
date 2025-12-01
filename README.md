# 📊 Portfolio Intelligence Lab  
**Advanced portfolio analytics dashboard built with Python, Streamlit, and real market data.**

---

<p align="center">
  <img src="https://dummyimage.com/1200x250/050509/1E6CFF&text=Portfolio+Intelligence+Lab" alt="Banner">
</p>

---

## 🚀 Overview

The **Portfolio Intelligence Lab** is an interactive financial analytics dashboard that brings together the core tools used by modern portfolio managers.  
It transforms raw market data into clear insights through:

- Portfolio risk & performance metrics  
- Benchmark comparisons  
- Monte Carlo simulations  
- Mean–variance optimization (efficient frontier, min-vol, max-Sharpe portfolios)  
- Real-time data display with customizable inputs  

This app is designed to balance **professional quant tools** with **clean UI design**, making complex analytics intuitive and visually appealing.

---

## ✨ Key Features

### 📈 Price & Performance Visualization  
- Multi-asset price indexing  
- Portfolio value evolution  
- Optional integrated candlestick viewer  
- Dark-theme Plotly charts

### 📊 Portfolio Risk Analytics  
- Annualized return  
- Volatility  
- Sharpe ratio  
- Max drawdown  
- Correlation matrix  
- Optional Value-at-Risk (95%)  
- Beta vs benchmark  

### 📐 Benchmark Comparison  
- Aligns portfolio and benchmark returns  
- Calculates excess return, volatility differences, Sharpe ratios  
- Side-by-side cumulative return charts  

### 🎲 Monte Carlo Simulation  
- User-controlled investment amount, years, and number of simulations  
- Probability distribution of final portfolio values  
- 5th/50th/95th percentile outcomes  
- Dark-themed histogram  

### 🧮 Mean–Variance Optimization  
- Efficient frontier  
- Minimum-volatility portfolio  
- Maximum-Sharpe portfolio  
- Clean 2D optimization plot  

### 🧊 Sidebar Control Panel  
- Frosted-glass design  
- Expanding sections (Portfolio, Benchmark, Monte Carlo)  
- Fully theme-matched sliders, radios, tags, inputs  

### 👤 About Section  
- Bio, contact information, CV button  
- Project explanation  
- Skills demonstrated  

---

## 🛠️ Tech Stack

- **Python 3.x**  
- **Streamlit** (UI framework)  
- **yfinance** (market data)  
- **NumPy / Pandas** (data processing)  
- **Plotly** (interactive charts)  
- **SciPy** (optimization)  

---

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/portfolio-intelligence-lab.git
cd portfolio-intelligence-lab

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

---

## 📁 Project Structure

```
portfolio-intelligence-lab/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── assets/                 # (Optional) screenshots, banners, CV, images
│   └── banner.png
└── data/                   # (Optional) sample CSV portfolio files
```

---

## 🧪 How to Use the App

1. Enter tickers manually or upload a portfolio CSV  
2. Choose data frequency & historical period  
3. Adjust weightings or holdings  
4. Select a benchmark  
5. Explore performance metrics  
6. Run Monte Carlo simulations  
7. Optimize your portfolio  
8. Review the About section for project context  

---

## 👤 About the Author

**Simon Porter**  
International Business Management @ Mälardalen University  
Focused on finance, investing, quantitative tools, and data-driven decision making.

- 📧 Email: **spr24003@mdu.student.se**  
- 🔗 LinkedIn: [linkedin.com/in/simon-porter-76090532b](https://linkedin.com/in/simon-porter-76090532b)

---

## 📄 License

This project is open-source and available under the **MIT License**.

