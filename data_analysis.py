import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def process_and_visualize_diet_data(file_path):
    # 1. data clean
    print("Loading dataset...")
    df = pd.read_csv(file_path)
    
    print("Cleaning missing values...")
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
    
    # 2. Metrics
    print("Computing metrics (ratios)...")
    df['Protein_to_Carbs_ratio'] = df['Protein(g)'] / (df['Carbs(g)'] + 1e-5)
    df['Carbs_to_Fat_ratio'] = df['Carbs(g)'] / (df['Fat(g)'] + 1e-5)
    
    # 3. analysis & output
    print("\n" + "="*40 + "\n--- [Insights & Statistics] ---\n" + "="*40)
    
    # Calculate the average macronutrients for each dietary type.
    avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()
    print("\n[1. Average Macronutrients per Diet Type]:")
    print(avg_macros)
    
    # Identify the diet type with the highest protein content across all recipes.
    highest_protein_idx = df['Protein(g)'].idxmax()
    highest_protein_diet = df.loc[highest_protein_idx, 'Diet_type']
    highest_protein_recipe = df.loc[highest_protein_idx, 'Recipe_name']
    highest_protein_val = df.loc[highest_protein_idx, 'Protein(g)']
    print(f"\n[2. Highest Protein Diet Type Across All Recipes]:\n--> {highest_protein_diet} ({highest_protein_recipe} - {highest_protein_val}g)")
    
    # Identify the most common cuisines for each diet type
    print("\n[3. Most Common Cuisines per Diet Type]:")
    most_common_cuisines = df.groupby('Diet_type')['Cuisine_type'].agg(lambda x: x.mode()[0] if not x.mode().empty else "Unknown")
    print(most_common_cuisines)
    
    # Identify the top 5 protein-rich recipes for each diet type.
    top_protein_per_diet = df.sort_values('Protein(g)', ascending=False).groupby('Diet_type').head(5)
    
    
    # 4.data visualization
    print("\nGenerating plots...")
    os.makedirs('plots', exist_ok=True)
    
    sns.set_theme(style="whitegrid")
    
    # 1: Bar Chart
    plt.figure(figsize=(12, 6))
    avg_macros_melted = avg_macros.reset_index().melt(id_vars='Diet_type', var_name='Nutrient', value_name='Grams')
    sns.barplot(data=avg_macros_melted, x='Diet_type', y='Grams', hue='Nutrient')
    plt.title('Average Macronutrient Content by Diet Type')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('plots/bar_avg_macronutrients.png')
    plt.close()
    
    # 2: Heatmap
    plt.figure(figsize=(10, 6))
    sns.heatmap(avg_macros, annot=True, cmap='YlGnBu', fmt=".2f", linewidths=.5)
    plt.title('Heatmap of Average Macronutrients by Diet Type')
    plt.tight_layout()
    plt.savefig('plots/heatmap_diet_macros.png')
    plt.close()
    
    # 3: Scatter Plot
    plt.figure(figsize=(14, 7))
    sns.scatterplot(data=top_protein_per_diet, x='Cuisine_type', y='Protein(g)', hue='Diet_type', s=100)
    plt.title('Top 5 Protein-Rich Recipes Distribution Across Cuisines')
    plt.xticks(rotation=90)
    plt.ylabel('Protein Content (g)')
    plt.xlabel('Cuisine Type')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('plots/scatter_top_protein.png')
    plt.close()
    
    print("All plots saved in 'plots/' directory successfully.")

if __name__ == "__main__":
    file_path = 'All_Diets.csv'
    process_and_visualize_diet_data(file_path)