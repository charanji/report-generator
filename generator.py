"""
Automated Report Generator - Transform data into professional reports.

This script reads analytics data from a CSV file and generates:
- Automatic statistical analysis
- Correlation and trend detection
- Professional Markdown reports
- Actionable insights and recommendations

Skills learned:
- Report generation (creating documents programmatically)
- Template-based content (consistency and automation)
- Markdown formatting (professional text formatting)
- Automation thinking (eliminating manual work)
- Data → insights → communication pipeline
"""

import pandas as pd
from datetime import datetime
import os


def load_data(filename):
    """
    Load analytics data from a CSV file.
    
    Args:
        filename (str): Path to CSV file
        
    Returns:
        pd.DataFrame: Data with date, mood, sleep, energy columns
    """
    try:
        df = pd.read_csv(filename)
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date').reset_index(drop=True)
        return df
    except FileNotFoundError:
        print(f"Error: Could not find {filename}")
        return None


def calculate_statistics(df):
    """
    Calculate statistical measures from the data.
    
    Args:
        df (pd.DataFrame): Analytics data
        
    Returns:
        dict: Dictionary containing all statistics
    """
    stats = {
        # Mood stats
        'mood_avg': df['mood'].mean(),
        'mood_median': df['mood'].median(),
        'mood_min': df['mood'].min(),
        'mood_max': df['mood'].max(),
        'mood_std': df['mood'].std(),
        
        # Sleep stats
        'sleep_avg': df['sleep'].mean(),
        'sleep_median': df['sleep'].median(),
        'sleep_min': df['sleep'].min(),
        'sleep_max': df['sleep'].max(),
        
        # Energy stats
        'energy_avg': df['energy'].mean(),
        'energy_median': df['energy'].median(),
        'energy_min': df['energy'].min(),
        'energy_max': df['energy'].max(),
        
        # Correlations
        'corr_sleep_mood': df['sleep'].corr(df['mood']),
        'corr_sleep_energy': df['sleep'].corr(df['energy']),
        'corr_mood_energy': df['mood'].corr(df['energy']),
        
        # Data info
        'days_tracked': len(df),
        'start_date': df['date'].min().strftime('%Y-%m-%d'),
        'end_date': df['date'].max().strftime('%Y-%m-%d'),
    }
    return stats


def generate_insights(df, stats):
    """
    Generate human-readable insights from statistics.
    
    Args:
        df (pd.DataFrame): Analytics data
        stats (dict): Calculated statistics
        
    Returns:
        dict: Dictionary containing insight texts
    """
    insights = []
    recommendations = []
    
    # Mood insights
    if stats['mood_avg'] >= 7.5:
        insights.append(f"Overall mood is positive (average {stats['mood_avg']:.1f}/10)")
    elif stats['mood_avg'] >= 5:
        insights.append(f"Mood is moderate (average {stats['mood_avg']:.1f}/10)")
    else:
        insights.append(f"Mood has been lower than desired (average {stats['mood_avg']:.1f}/10)")
    
    # Sleep insights
    if stats['sleep_avg'] >= 7.5:
        insights.append(f"Sleep quality is good (average {stats['sleep_avg']:.1f} hours)")
        recommendations.append("Maintain current sleep schedule for optimal well-being")
    elif stats['sleep_avg'] >= 6.5:
        insights.append(f"Sleep is adequate (average {stats['sleep_avg']:.1f} hours)")
        recommendations.append("Consider increasing sleep to 7.5+ hours for better mood stability")
    else:
        insights.append(f"Sleep is below recommended levels (average {stats['sleep_avg']:.1f} hours)")
        recommendations.append("Prioritize getting 7.5+ hours of sleep per night")
    
    # Energy insights
    if stats['energy_avg'] >= 7:
        insights.append(f"Energy levels are consistently high (average {stats['energy_avg']:.1f}/10)")
    elif stats['energy_avg'] >= 5:
        insights.append(f"Energy is moderate (average {stats['energy_avg']:.1f}/10)")
    else:
        insights.append(f"Energy has been lower than ideal (average {stats['energy_avg']:.1f}/10)")
    
    # Correlation insights
    if abs(stats['corr_sleep_mood']) > 0.7:
        insights.append(f"Sleep strongly affects mood (correlation: {stats['corr_sleep_mood']:.2f})")
        recommendations.append("Sleep quality is your biggest mood driver—prioritize it")
    elif abs(stats['corr_sleep_mood']) > 0.4:
        insights.append(f"Sleep moderately affects mood (correlation: {stats['corr_sleep_mood']:.2f})")
        recommendations.append("Improve sleep to see mood improvements")
    
    if abs(stats['corr_sleep_energy']) > 0.7:
        insights.append(f"Sleep strongly affects energy (correlation: {stats['corr_sleep_energy']:.2f})")
    
    if abs(stats['corr_mood_energy']) > 0.7:
        insights.append(f"Mood and energy are closely linked (correlation: {stats['corr_mood_energy']:.2f})")
    
    # Trend insights
    mood_trend = df['mood'].iloc[-7:].mean() - df['mood'].iloc[:7].mean()
    if mood_trend > 0.5:
        insights.append(f"Mood is improving (recent week {mood_trend:.1f} points higher)")
        recommendations.append("Keep doing what's working—continue current habits")
    elif mood_trend < -0.5:
        insights.append(f"Mood is declining (recent week {abs(mood_trend):.1f} points lower)")
        recommendations.append("Investigate what changed; consider adjusting sleep or activities")
    
    return {
        'insights': insights,
        'recommendations': recommendations
    }


def create_report(df, stats, insights_data):
    """
    Generate a professional Markdown report from data and insights.
    
    Args:
        df (pd.DataFrame): Analytics data
        stats (dict): Calculated statistics
        insights_data (dict): Generated insights
        
    Returns:
        str: Markdown formatted report
    """
    # Report header
    report = f"""# Analytics Report

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

---

## Overview

- **Days Analyzed:** {stats['days_tracked']}
- **Date Range:** {stats['start_date']} to {stats['end_date']}
- **Metrics Tracked:** Mood, Sleep, Energy

---

## Statistics

### Mood
- **Average:** {stats['mood_avg']:.1f}/10
- **Median:** {stats['mood_median']:.1f}/10
- **Range:** {stats['mood_min']:.0f} - {stats['mood_max']:.0f}
- **Std Dev:** {stats['mood_std']:.2f}

### Sleep
- **Average:** {stats['sleep_avg']:.1f} hours
- **Median:** {stats['sleep_median']:.1f} hours
- **Range:** {stats['sleep_min']:.1f} - {stats['sleep_max']:.1f} hours

### Energy
- **Average:** {stats['energy_avg']:.1f}/10
- **Median:** {stats['energy_median']:.1f}/10
- **Range:** {stats['energy_min']:.0f} - {stats['energy_max']:.0f}

---

## Correlations

How metrics relate to each other:

| Relationship | Correlation | Strength |
|---|---|---|
| Sleep ↔ Mood | {stats['corr_sleep_mood']:.2f} | {"Strong" if abs(stats['corr_sleep_mood']) > 0.7 else "Moderate" if abs(stats['corr_sleep_mood']) > 0.4 else "Weak"} |
| Sleep ↔ Energy | {stats['corr_sleep_energy']:.2f} | {"Strong" if abs(stats['corr_sleep_energy']) > 0.7 else "Moderate" if abs(stats['corr_sleep_energy']) > 0.4 else "Weak"} |
| Mood ↔ Energy | {stats['corr_mood_energy']:.2f} | {"Strong" if abs(stats['corr_mood_energy']) > 0.7 else "Moderate" if abs(stats['corr_mood_energy']) > 0.4 else "Weak"} |

---

## Key Findings

"""
    
    # Add insights
    for insight in insights_data['insights']:
        report += f"- {insight}\n"
    
    # Recommendations section
    report += f"""
---

## Recommendations

Based on the data analysis:

"""
    
    for i, rec in enumerate(insights_data['recommendations'], 1):
        report += f"{i}. {rec}\n"
    
    # Footer
    report += f"""
---

## Next Steps

1. Continue tracking these metrics daily
2. Test recommendations and observe changes
3. Look for patterns in mood and sleep
4. Adjust habits based on what works best for you

---

*Report generated automatically by Automated Report Generator*
"""
    
    return report


def save_report(report, filename='reports/analytics-report.md'):
    """
    Save the report to a Markdown file.
    
    Args:
        report (str): Markdown report content
        filename (str): Path to save the report
    """
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Save report
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"✓ Report saved: {filename}")


def main():
    """
    Main function: Load data, analyze, generate and save report.
    """
    print("=" * 60)
    print("AUTOMATED REPORT GENERATOR".center(60))
    print("=" * 60 + "\n")
    
    # Load data
    print("Loading data...")
    df = load_data('sample_data.csv')
    
    if df is None:
        print("Failed to load data.")
        return
    
    print(f"✓ Loaded {len(df)} days of data\n")
    
    # Calculate statistics
    print("Calculating statistics...")
    stats = calculate_statistics(df)
    print("✓ Statistics calculated\n")
    
    # Generate insights
    print("Generating insights...")
    insights_data = generate_insights(df, stats)
    print("✓ Insights generated\n")
    
    # Create report
    print("Creating report...")
    report = create_report(df, stats, insights_data)
    print("✓ Report created\n")
    
    # Save report
    print("Saving report...")
    save_report(report)
    
    # Print summary
    print("\n" + "=" * 60)
    print("REPORT SUMMARY".center(60))
    print("=" * 60)
    print(f"\nDays Analyzed: {stats['days_tracked']}")
    print(f"Average Mood: {stats['mood_avg']:.1f}/10")
    print(f"Average Sleep: {stats['sleep_avg']:.1f} hours")
    print(f"Sleep-Mood Correlation: {stats['corr_sleep_mood']:.2f}")
    print(f"\nKey Findings: {len(insights_data['insights'])}")
    print(f"Recommendations: {len(insights_data['recommendations'])}")
    print("\n✓ Report generated successfully!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()