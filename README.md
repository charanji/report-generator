# Automated Report Generator 📄

A Python tool that reads analytics data and automatically generates professional reports in Markdown format. Perfect for creating weekly summaries, client reports, or personal insights.

## What It Does

Transform raw data into readable reports:
- **Automatic analysis** — No manual calculations
- **Professional formatting** — Markdown output
- **Key insights** — Highlights important findings
- **Actionable recommendations** — What to do based on data
- **Shareable format** — Easy to email, convert to PDF, or publish

## Installation

### Prerequisites
- Python 3.13 or higher
- Git

### Setup

1. Clone this repository:
```bash
git clone <your-github-url>
cd report-generator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the generator:
```bash
python generator.py
```

## Usage

### Using Sample Data
```bash
python generator.py
```

This analyzes `sample_data.csv` and generates `reports/analytics-report.md`

### Using Your Own Data

1. Create a CSV file with columns: `date`, `mood`, `sleep`, `energy`
2. Edit `generator.py` and change the filename:
```python
   df = load_data('your_file.csv')
```
3. Run: `python generator.py`

## Output

Generates a Markdown report file with:
- Report title and date
- Data overview (number of days, date range)
- Statistical summary (averages, medians, ranges)
- Correlation analysis (how metrics relate)
- Key findings (important patterns)
- Recommendations (actionable insights)

### Example Report Section

```markdown
# Analytics Report
Generated: 2026-06-24

## Overview
- Days analyzed: 35
- Date range: 2026-05-24 to 2026-06-27
- Metrics tracked: mood, sleep, energy

## Statistics
### Mood
- Average: 7.4/10
- Median: 8.0/10
- Range: 5.0 - 9.0

## Key Findings
- Sleep significantly affects mood (r=0.87)
- Average sleep is healthy (7.6 hours)
- Energy peaks on high-sleep days

## Recommendations
- Maintain 7.5+ hours of sleep for mood stability
- Track correlation between sleep and productivity
- Consider factors affecting low-mood days
```

## Data Format

Your CSV should look like:
date,mood,sleep,energy

2026-05-24,7,7.5,7

2026-05-25,8,8.0,8

2026-05-26,6,6.5,6

- **date**: YYYY-MM-DD format
- **mood**: 1-10 scale (1=terrible, 10=amazing)
- **sleep**: Hours slept (decimal OK)
- **energy**: 1-10 scale (1=exhausted, 10=energized)

## How It Works

1. **Load data** from CSV file using Pandas
2. **Calculate statistics** (averages, correlations, trends)
3. **Generate insights** (interpret the statistics)
4. **Create report** using template-based generation
5. **Save as Markdown** (easy to share and convert)

## What I Learned Building This

- **Report generation** — Turning data into documents
- **Template-based content** — Using templates for consistency
- **Markdown formatting** — Professional text formatting
- **Automation thinking** — Eliminating manual work
- **Data pipeline** — Data → Analysis → Communication
- **String formatting** — Creating nicely formatted output

## Automation Opportunities

This tool can be extended to:
- Generate reports on a schedule (daily, weekly)
- Email reports automatically
- Create multiple reports from batch data
- Convert Markdown to PDF
- Generate reports for multiple users

## Next Steps

After this project, I'll build:
- Project 6: Web Scraper (getting raw data)
- Project 7: Web App (interactive product)
- And 3 more progressively complex products...

---

Built as part of a 10-project product-building curriculum.