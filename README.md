# 🏨 StaySure - Smart Hotel Booking Cancellation Analyzer

Hey! 👋 I'm Shivam Dubey, and welcome to **StaySure** - a smart tool that helps hotels and students understand booking cancellation patterns and predict cancellation risks.

## 🤔 What is StaySure?

StaySure is a data analysis tool that helps solve one of the biggest problems in the hotel industry - **booking cancellations**. Hotels lose money when customers book rooms but then cancel, leaving rooms empty that could have been sold to other guests.

This tool analyzes booking data to find patterns and helps predict which bookings are more likely to get cancelled.

## 🎯 The Problem We're Solving

**Hotel Industry Challenge:**
- Customers book rooms in advance but many cancel later
- Hotels lose revenue because blocked rooms stay empty
- No easy way to predict which bookings will be cancelled
- Hotels struggle to optimize their booking strategies

**Our Solution:**
- Analyze historical booking data to find cancellation patterns
- Identify factors that lead to more cancellations
- Create visual insights through charts and graphs
- Calculate a "Cancellation Risk Score" for each booking type

## ✨ What StaySure Can Do

- **📊 Smart Analysis**: Discover cancellation trends and statistics
- **📈 Visual Insights**: Beautiful charts showing booking patterns
- **🎯 Risk Scoring**: Calculate cancellation probability (0-100%)
- **📋 Pattern Detection**: Find which factors cause more cancellations
- **🔍 Data Exploration**: Understand customer booking behavior

## 📁 Project Structure

```
StaySure/
│── data/
│   └── hotel_bookings.csv     # Hotel booking dataset
│── analysis.py                # Core analysis functions
│── visualize.py               # Chart and graph generation
│── main.py                    # Main program with CLI menu
│── requirements.txt           # Required Python packages
└── README.md                  # This guide you're reading
```

## 🚀 Quick Start

### Installation
1. Make sure Python 3.6+ is installed
2. Download this project
3. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

### Running StaySure
```bash
python main.py
```

You'll see a friendly menu:
```
==================================================
   Welcome to StaySure – Hotel Cancellation Analyzer   
==================================================
This tool helps you understand booking cancellation trends.

Choose an option:
1. Run cancellation analysis
2. Show graphs/visualizations  
3. Exit

Enter your choice (1-3): 
```

## 💡 How to Use

### Option 1: Run Analysis
- Loads hotel booking data from CSV
- Calculates key statistics like cancellation rates
- Shows insights about booking patterns
- Identifies high-risk booking types

**Sample Analysis Output:**
```
📊 StaySure Analysis Results:

Overall Cancellation Rate: 37.2%
Total Bookings Analyzed: 15,842

🔍 Key Insights:
• Short stays (1-2 nights): 45% cancellation rate
• Long advance bookings (>60 days): 52% cancellation rate  
• Weekend bookings: 41% cancellation rate
• Business travelers: 28% cancellation rate
• Leisure travelers: 43% cancellation rate

⚠️ High Risk Factors:
1. Advance booking >90 days
2. Stay duration <3 nights  
3. No deposit paid
4. Special requests >2
```

### Option 2: Visual Insights
- Creates beautiful charts and graphs
- Shows cancellation trends over time
- Compares different customer segments
- Visualizes risk factors

**Charts Generated:**
- **Cancellation Rate by Lead Time**: How advance booking affects cancellations
- **Stay Duration vs Cancellation**: Short vs long stay patterns
- **Seasonal Trends**: Which months have more cancellations
- **Customer Segment Analysis**: Business vs leisure traveler patterns
- **Risk Score Distribution**: How bookings are distributed by risk level

## 📊 Sample Dataset Features

The hotel booking dataset includes:
- **Customer Details**: Country, customer type (business/leisure)
- **Booking Info**: Lead time, stay duration, room type
- **Service Details**: Meal plan, special requests, deposit
- **Outcome**: Whether booking was cancelled (Yes/No)

## 🧠 What You'll Learn

Using StaySure helps you understand:

**For Students:**
- Data analysis with pandas
- Data visualization with matplotlib  
- Pattern recognition in real business data
- Statistical analysis and insights

**For Hotel Management:**
- Customer booking behavior
- Risk factors for cancellations
- Revenue optimization strategies
- Data-driven decision making

## 🎯 Key Insights You Can Discover

**Typical Findings:**
- **Lead Time Effect**: Bookings made 60+ days in advance have higher cancellation rates
- **Stay Duration**: Very short stays (1-2 nights) cancel more often
- **Seasonality**: Summer bookings might have different patterns than winter
- **Customer Type**: Business travelers usually cancel less than leisure travelers
- **Deposit Impact**: Bookings with deposits have lower cancellation rates

## 💻 Perfect for Chromebooks

StaySure is designed to be lightweight:
- **Simple Dependencies**: Just pandas and matplotlib
- **Small Dataset**: CSV file under 5MB
- **No Heavy ML**: Focus on analysis rather than complex algorithms
- **Fast Performance**: Quick analysis even on basic hardware

## 🎓 Educational Value

**Great for:**
- **College Projects**: Data analysis and visualization assignment
- **Business Students**: Understanding hospitality industry challenges
- **Data Science Learning**: Real-world dataset practice
- **Research Projects**: Hotel management and revenue optimization studies

## 📈 Business Impact

**For Hotels:**
- Better understand cancellation patterns
- Identify high-risk bookings early
- Optimize pricing and booking policies
- Reduce revenue loss from cancellations

**For Students:**
- Portfolio project for data analysis skills
- Understanding of business analytics
- Experience with real industry problems

## ⚙️ Technical Features

- **Error Handling**: Won't crash on bad data or user input
- **Data Validation**: Checks dataset format and completeness
- **Interactive Menus**: User-friendly command-line interface
- **Export Options**: Save analysis results and charts
- **Flexible Analysis**: Works with different hotel booking datasets

## 🔮 Future Enhancements

I'm planning to add:
- **Predictive Modeling**: Simple ML models for better prediction
- **Web Dashboard**: Browser-based interface
- **Multi-hotel Comparison**: Analyze multiple properties
- **Revenue Impact Calculator**: Show financial impact of cancellations
- **Booking Optimization Suggestions**: Actionable recommendations

## 🤝 Want to Contribute?

Found interesting patterns in hotel data? Have ideas for new analysis features? I'd love to hear from you! This project started as a way to solve real business problems with data.

## 📝 Example Analysis Session

```bash
$ python main.py

==================================================
   Welcome to StaySure – Hotel Cancellation Analyzer   
==================================================

Choose an option: 1

🔄 Loading hotel booking data...
✅ Data loaded successfully! 15,842 bookings analyzed.

📊 Quick Stats:
- Overall cancellation rate: 37.2%
- Average lead time: 104 days
- Most common stay: 3 nights

🔍 Risk Analysis:
High-risk bookings (>70% cancellation chance): 8.4%
Medium-risk bookings (30-70% chance): 45.1%
Low-risk bookings (<30% chance): 46.5%

Choose option: 2

📈 Generating visualizations...
✅ Charts saved in /exports folder:
- cancellation_by_leadtime.png
- duration_vs_cancellation.png  
- seasonal_trends.png
- risk_score_distribution.png
```

## ⚠️ Data Privacy Note

This tool works with anonymized booking data. No personal customer information is stored or analyzed. All insights are based on booking patterns and business metrics only.

## 🎯 Final Thoughts

Hotels deal with cancellations every day, and it's a real business challenge that costs millions in lost revenue. StaySure makes it easy to understand these patterns and start making data-driven decisions.

Whether you're a student learning data analysis, a hotel manager trying to optimize bookings, or someone curious about the hospitality industry, this tool provides valuable insights in an easy-to-understand format.

The best part? You're learning valuable data analysis skills while solving real business problems. That's the kind of experience that looks great on resumes and helps in interviews!

Happy analyzing! 🏨📊

---

*Built with ❤️ by Shivam Dubey*

> **Disclaimer**: This tool is for educational and business analysis purposes. Hotel booking decisions should consider multiple factors beyond the insights provided by this tool.