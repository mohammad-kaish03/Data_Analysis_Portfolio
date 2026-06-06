import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

class MultiDomainAnalyzer:
    def __init__(self, output_vis_dir=None):
        if output_vis_dir is None:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            self.vis_dir = os.path.normpath(os.path.join(current_dir, "..", "visualizations"))
        else:
            self.vis_dir = output_vis_dir
            
        os.makedirs(self.vis_dir, exist_ok=True)
        sns.set_theme(style="whitegrid")
        plt.rcParams['figure.figsize'] = (10, 5)

    def validate_and_clean(self, filepath, dataset_name="Dataset", date_col=None):
        print(f"🔍 Auditing Data Quality for: {dataset_name}...")
        if not os.path.exists(filepath):
            print(f"   ⚠️ Skipping: File not found at {filepath}")
            return None
            
        try:
            df = pd.read_csv(filepath)
            if df.isnull().sum().sum() > 0:
                for col in df.columns:
                    if df[col].dtype in ['int64', 'float64']:
                        df[col] = df[col].fillna(df[col].median())
                    else:
                        df[col] = df[col].fillna(df[col].mode()[0])
            df = df.drop_duplicates()
            if date_col and date_col in df.columns:
                df[date_col] = pd.to_datetime(df[date_col])
            print(f"   ✅ Verified: {df.shape[0]} clean rows matched.")
            return df
        except Exception as e:
            print(f"   ❌ Critical Error reading file: {e}")
            return None

    def analyze_supermarket(self, df):
        """Project 1: Supermarket Retail"""
        df['Hour'] = pd.to_datetime(df['Time'], format='%H:%M').dt.hour
        prod_sales = df.groupby('Product_Line')['Total'].sum().sort_values(ascending=False)
        hourly_sales = df.groupby('Hour')['Total'].sum()
        
        plt.figure()
        sns.barplot(x=prod_sales.values, y=prod_sales.index, hue=prod_sales.index, palette="viridis", legend=False)
        plt.title("Revenue Mix by Department")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p1_product_revenue.png"))
        plt.close()

        plt.figure()
        sns.lineplot(x=hourly_sales.index, y=hourly_sales.values, marker="o", color="red")
        plt.title("Hourly Store Traffic")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p1_hourly_traffic.png"))
        plt.close()

        plt.figure()
        sns.scatterplot(data=df, x='Total', y='Rating', alpha=0.4, color="purple")
        plt.title("Transaction Sizes vs Customer Ratings")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p1_spending_vs_rating.png"))
        plt.close()

        return {"total_revenue": df['Total'].sum(), "peak_hour": hourly_sales.idxmax()}

    def analyze_students(self, df):
        """Project 2: Education Domain"""
        corr_val = df['Attendance_Rate'].corr(df['Final_Exam_Score'])
        pass_rate = (df['Passed'] == 'Yes').mean() * 100
        
        plt.figure()
        sns.regplot(data=df, x='Attendance_Rate', y='Final_Exam_Score', scatter_kws={'alpha':0.5}, line_kws={'color':'red'})
        plt.title("Impact of Attendance on Final Exam Scores")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p2_attendance_impact.png"))
        plt.close()

        plt.figure()
        sns.histplot(df['Final_Exam_Score'], kde=True, color="blue")
        plt.title("Distribution Grade Curve")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p2_grade_distribution.png"))
        plt.close()

        plt.figure()
        sns.boxplot(data=df, x='Passed', y='Study_Hours_Per_Week', hue='Passed', palette="Set2", legend=False)
        plt.title("Weekly Study Hours vs Passing Status")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p2_study_hours_vs_pass.png"))
        plt.close()

        return {"pass_rate": pass_rate, "correlation": corr_val}

    def analyze_weather(self, df):
        """Project 3: Weather/Climate Domain"""
        plt.figure()
        sns.lineplot(data=df, x=df.index, y='Temperature_C', color='orange')
        plt.title("Temperature Dynamics Timeline")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p3_temp_trends.png"))
        plt.close()

        plt.figure()
        sns.kdeplot(df['Rainfall_mm'], fill=True, color="teal")
        plt.title("Rainfall Distribution Intensity Map")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p3_rainfall_distribution.png"))
        plt.close()

        plt.figure()
        sns.scatterplot(data=df, x='Temperature_C', y='Humidity_Pct', alpha=0.6, color="green")
        plt.title("Atmospheric Correlation: Temperature vs Humidity")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p3_temp_vs_humidity.png"))
        plt.close()

        return {"max_temp": df['Temperature_C'].max(), "total_rain": df['Rainfall_mm'].sum()}

    def analyze_real_estate(self, df):
        """Project 4: Housing Market Asset Finance"""
        groups = [frame['Price'].values for name, frame in df.groupby('Location')]
        f_stat, p_val = stats.f_oneway(*groups)
        corr_matrix = df[['Area', 'Bedrooms', 'Bathrooms', 'Age', 'Price']].corr()
        
        plt.figure()
        sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
        plt.title("Feature Dependency Heatmap Matrix")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p4_correlation_matrix.png"))
        plt.close()

        plt.figure()
        sns.boxplot(data=df, x='Location', y='Price', hue='Location', palette="Set2", legend=False)
        plt.title("Valuations Spreads Across Geographic Clusters")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p4_location_boxplots.png"))
        plt.close()

        plt.figure()
        sns.regplot(data=df, x='Age', y='Price', scatter_kws={'alpha':0.3}, line_kws={'color':'red'})
        plt.title("Asset Depreciation: Property Age vs Market Value")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p4_age_depreciation.png"))
        plt.close()

        return {"avg_price": df['Price'].mean(), "anova_p_value": p_val}

    def analyze_healthcare(self, df):
        """Project 5: Healthcare Analytics"""
        plt.figure()
        sns.histplot(data=df, x='Length_of_Stay_Days', hue='Admission_Type', multiple='stack', palette='muted')
        plt.title("Clinical Admission Duration Profiles")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p5_stay_duration.png"))
        plt.close()

        plt.figure()
        sns.barplot(data=df, x='Admission_Type', y='Treatment_Cost_USD', hue='Admission_Type', legend=False, palette='pastel')
        plt.title("Mean Treatment Financial Expenses by Admission Modality")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p5_admission_costs.png"))
        plt.close()

        plt.figure()
        sns.stripplot(data=df, x='Recovery_Rating', y='Age', alpha=0.5, hue='Recovery_Rating', legend=False, palette='magma')
        plt.title("Patient Age vs Recovery Index Rating Score")
        plt.tight_layout()
        plt.savefig(os.path.join(self.vis_dir, "p5_age_vs_recovery.png"))
        plt.close()

        return {"avg_stay": df['Length_of_Stay_Days'].mean(), "total_cost": df['Treatment_Cost_USD'].sum()}