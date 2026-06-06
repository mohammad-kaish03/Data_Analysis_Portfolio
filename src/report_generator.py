import os
import sys


current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

from analytics import MultiDomainAnalyzer

def find_working_path(filename):
    """Checks data subfolder first, then root folder dynamically."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Target attempts
    data_folder_path = os.path.normpath(os.path.join(current_dir, "..", "data", filename))
    root_folder_path = os.path.normpath(os.path.join(current_dir, "..", filename))
    
    if os.path.exists(data_folder_path):
        return data_folder_path
    elif os.path.exists(root_folder_path):
        return root_folder_path
    else:
       
        alt_data = os.path.join(r"d:\project\data_analysis_portfolio\data", filename)
        alt_root = os.path.join(r"d:\project\data_analysis_portfolio", filename)
        if os.path.exists(alt_data): return alt_data
        if os.path.exists(alt_root): return alt_root
    return root_folder_path # Fallback

def main():
    analyzer = MultiDomainAnalyzer()
    
    print("\n==================================================================")
    print("🚀 MASTER PORTFOLIO COMPILER ENGINE ACTIVATED")
    print("==================================================================\n")
    
  
    # PROJECT 1: SUPERMARKET SALES
    
    p1_path = find_working_path("supermarket_sales.csv")
    market_df = analyzer.validate_and_clean(p1_path, "Project 1: Supermarket Retail", date_col="Date")
    if market_df is not None:
        p1 = analyzer.analyze_supermarket(market_df)
        print("   📊 INSIGHT HIGHLIGHTS (RETAIL):")
        print(f"   • Gross Revenue: ${p1['total_revenue']:,.2f}")
        print(f"   • Peak Business Hour: {p1['peak_hour']}:00\n")

    
    # PROJECT 2: STUDENT PERFORMANCE

    p2_path = find_working_path("student_performance.csv")
    student_df = analyzer.validate_and_clean(p2_path, "Project 2: Educational Analytics")
    if student_df is not None:
        p2 = analyzer.analyze_students(student_df)
        print("   📊 INSIGHT HIGHLIGHTS (EDUCATION):")
        print(f"   • Global Passing Rate: {p2['pass_rate']:.1f}%")
        print(f"   • Attendance-Performance Correlation: {p2['correlation']:.2f}\n")

    
    # PROJECT 3: WEATHER DATA
   
    p3_path = find_working_path("weather_data.csv")
    weather_df = analyzer.validate_and_clean(p3_path, "Project 3: Climate Trends")
    if weather_df is not None:
        p3 = analyzer.analyze_weather(weather_df)
        print("   📊 INSIGHT HIGHLIGHTS (WEATHER):")
        print(f"   • Max Temperature: {p3['max_temp']}°C")
        print(f"   • Annual Rainfall: {p3['total_rain']:,.1f} mm\n")

 
    # PROJECT 4: HOUSING MARKET FINANCE
   
    p4_path = find_working_path("house_prices.csv")
    house_df = analyzer.validate_and_clean(p4_path, "Project 4: Asset Finance Real Estate")
    if house_df is not None:
        p4 = analyzer.analyze_real_estate(house_df)
        print("   📊 INSIGHT HIGHLIGHTS (FINANCE/REAL ESTATE):")
        print(f"   • Mean Valuation: ${p4['avg_price']:,.2f}")
        print(f"   • ANOVA P-Value: {p4['anova_p_value']:.4e}\n")

  
    # PROJECT 5: HEALTHCARE TRENDS
  
    p5_path = find_working_path("healthcare_trends.csv")
    health_df = analyzer.validate_and_clean(p5_path, "Project 5: Healthcare Clinical Trends")
    if health_df is not None:
        p5 = analyzer.analyze_healthcare(health_df)
        print("   📊 INSIGHT HIGHLIGHTS (HEALTHCARE):")
        print(f"   • Avg Stay Duration: {p5['avg_stay']:.1f} Days")
        print(f"   • Total System Expenditures: ${p5['total_cost']:,.2f}\n")

    print("==================================================================")
    print("✅ MASTER PORTFOLIO RUN COMPLETE!")
    print("   All charts have been compiled into your /visualizations/ directory.")
    print("==================================================================\n")

if __name__ == "__main__":
    main()