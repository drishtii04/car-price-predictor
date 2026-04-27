"""
Utility functions for visualization and data analysis
Supports EDA plotting and results visualization
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from sklearn.metrics import confusion_matrix
import warnings
warnings.filterwarnings('ignore')


class DataVisualizer:
    """
    Utility class for visualizing data and model results
    """
    
    @staticmethod
    def set_style():
        """Set visualization style"""
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 6)
        plt.rcParams['font.size'] = 10
    
    @staticmethod
    def plot_correlation_matrix(data, title="Correlation Matrix"):
        """
        Plot correlation matrix heatmap
        
        Args:
            data (DataFrame): Numeric data for correlation
            title (str): Title for the plot
        """
        DataVisualizer.set_style()
        
        correlation_matrix = data.corr(numeric_only=True)
        plt.figure(figsize=(10, 8))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', 
                   center=0, fmt='.2f', square=True)
        plt.title(title, fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_feature_distribution(data, features, title="Feature Distribution"):
        """
        Plot distributions of features
        
        Args:
            data (DataFrame): Dataset
            features (list): Feature columns to plot
            title (str): Title for the plot
        """
        DataVisualizer.set_style()
        
        fig, axes = plt.subplots(len(features), 1, figsize=(10, 3*len(features)))
        if len(features) == 1:
            axes = [axes]
        
        for idx, feature in enumerate(features):
            axes[idx].hist(data[feature], bins=20, color='skyblue', edgecolor='black')
            axes[idx].set_title(f"Distribution of {feature}", fontweight='bold')
            axes[idx].set_xlabel(feature)
            axes[idx].set_ylabel("Frequency")
        
        plt.suptitle(title, fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_feature_vs_target(data, features, target, title="Feature vs Target"):
        """
        Plot feature vs target variable
        
        Args:
            data (DataFrame): Dataset
            features (list): Feature columns
            target (str): Target column
            title (str): Title for the plot
        """
        DataVisualizer.set_style()
        
        fig, axes = plt.subplots(len(features), 1, figsize=(10, 3*len(features)))
        if len(features) == 1:
            axes = [axes]
        
        for idx, feature in enumerate(features):
            axes[idx].scatter(data[feature], data[target], alpha=0.6, color='steelblue')
            axes[idx].set_xlabel(feature, fontweight='bold')
            axes[idx].set_ylabel(target, fontweight='bold')
            axes[idx].set_title(f"{feature} vs {target}")
        
        plt.suptitle(title, fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_model_comparison(results_dict, metric='R² (Test)'):
        """
        Plot model comparison
        
        Args:
            results_dict (dict): Model results dictionary
            metric (str): Metric to compare
        """
        DataVisualizer.set_style()
        
        models = list(results_dict.keys())
        values = [results_dict[model][metric] for model in models]
        
        colors = ['#FF6B6B' if i != 2 else '#4ECDC4' for i in range(len(models))]
        
        plt.figure(figsize=(10, 6))
        bars = plt.bar(models, values, color=colors, edgecolor='black', linewidth=1.5)
        
        # Add value labels on bars
        for bar, value in zip(bars, values):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{value:.4f}',
                    ha='center', va='bottom', fontweight='bold')
        
        plt.ylabel(metric, fontweight='bold', fontsize=12)
        plt.title(f'Model Comparison - {metric}', fontweight='bold', fontsize=14)
        plt.ylim(0, max(values) * 1.15)
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_feature_importance(feature_names, importances, model_name="Model"):
        """
        Plot feature importance
        
        Args:
            feature_names (list): Feature names
            importances (array): Feature importance values
            model_name (str): Name of the model
        """
        DataVisualizer.set_style()
        
        # Sort by importance
        sorted_indices = np.argsort(importances)[::-1]
        sorted_features = [feature_names[i] for i in sorted_indices]
        sorted_importances = importances[sorted_indices]
        
        plt.figure(figsize=(10, 6))
        bars = plt.barh(sorted_features, sorted_importances, color='steelblue', edgecolor='black')
        
        # Add value labels
        for bar, value in zip(bars, sorted_importances):
            width = bar.get_width()
            plt.text(width, bar.get_y() + bar.get_height()/2.,
                    f'{value:.4f}',
                    ha='left', va='center', fontweight='bold', fontsize=10)
        
        plt.xlabel('Importance Score', fontweight='bold', fontsize=12)
        plt.title(f'{model_name} - Feature Importance', fontweight='bold', fontsize=14)
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_prediction_vs_actual(y_actual, y_predicted, model_name="Model"):
        """
        Plot predicted vs actual values
        
        Args:
            y_actual (array): Actual values
            y_predicted (array): Predicted values
            model_name (str): Name of the model
        """
        DataVisualizer.set_style()
        
        plt.figure(figsize=(10, 6))
        plt.scatter(y_actual, y_predicted, alpha=0.6, color='steelblue', s=50)
        
        # Plot perfect prediction line
        min_val = min(y_actual.min(), y_predicted.min())
        max_val = max(y_actual.max(), y_predicted.max())
        plt.plot([min_val, max_val], [min_val, max_val], 'r--', lw=2, label='Perfect Prediction')
        
        plt.xlabel('Actual Values', fontweight='bold', fontsize=12)
        plt.ylabel('Predicted Values', fontweight='bold', fontsize=12)
        plt.title(f'{model_name} - Predicted vs Actual', fontweight='bold', fontsize=14)
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.show()
    
    @staticmethod
    def plot_residuals(y_actual, y_predicted, model_name="Model"):
        """
        Plot residuals
        
        Args:
            y_actual (array): Actual values
            y_predicted (array): Predicted values
            model_name (str): Name of the model
        """
        DataVisualizer.set_style()
        
        residuals = y_actual - y_predicted
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Residuals scatter plot
        axes[0].scatter(y_predicted, residuals, alpha=0.6, color='steelblue')
        axes[0].axhline(y=0, color='r', linestyle='--', lw=2)
        axes[0].set_xlabel('Predicted Values', fontweight='bold')
        axes[0].set_ylabel('Residuals', fontweight='bold')
        axes[0].set_title('Residuals vs Predicted Values')
        axes[0].grid(alpha=0.3)
        
        # Residuals distribution
        axes[1].hist(residuals, bins=20, color='skyblue', edgecolor='black')
        axes[1].set_xlabel('Residuals', fontweight='bold')
        axes[1].set_ylabel('Frequency', fontweight='bold')
        axes[1].set_title('Distribution of Residuals')
        axes[1].axvline(x=0, color='r', linestyle='--', lw=2)
        axes[1].grid(alpha=0.3)
        
        plt.suptitle(f'{model_name} - Residual Analysis', fontweight='bold', fontsize=14)
        plt.tight_layout()
        plt.show()


class MetricsCalculator:
    """
    Utility class for calculating and formatting metrics
    """
    
    @staticmethod
    def format_metric(value, decimal_places=4):
        """Format metric value"""
        return f"{value:.{decimal_places}f}"
    
    @staticmethod
    def get_metric_description(metric_name):
        """Get description of a metric"""
        descriptions = {
            'R² Score': 'Coefficient of determination (0-1, higher is better)',
            'MSE': 'Mean Squared Error (lower is better)',
            'RMSE': 'Root Mean Squared Error (lower is better)',
            'MAE': 'Mean Absolute Error (lower is better)',
        }
        return descriptions.get(metric_name, 'Unknown metric')


# Example usage
if __name__ == "__main__":
    print("Visualization utilities loaded successfully!")
    print("Import this module to use DataVisualizer and MetricsCalculator classes")
