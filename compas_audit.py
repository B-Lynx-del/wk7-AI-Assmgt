"""
COMPAS Recidivism Dataset Bias Audit
Using AI Fairness 360 to analyze racial bias in risk scores
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# AI Fairness 360 imports
try:
    from aif360.datasets import BinaryLabelDataset
    from aif360.metrics import BinaryLabelDatasetMetric, ClassificationMetric
    from aif360.algorithms.preprocessing import Reweighing
    print("AIF360 loaded successfully")
except ImportError:
    print("Note: Install AIF360 with: pip install aif360")

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

# === FUNCTIONS ===

def load_compas_data():
    """
    Load the real COMPAS dataset using AIF360 or ProPublica CSV.
    Option 1: Use AIF360's built-in COMPAS loader.
    Option 2: Load ProPublica's CSV manually if downloaded.
    """
    try:
        # Option 1: AIF360 built-in dataset
        from aif360.datasets import CompasDataset
        dataset = CompasDataset()
        df = dataset.convert_to_dataframe()[0]
    except Exception as e:
        print("AIF360 COMPAS loader not available, falling back to CSV...")
        # Option 2: Load ProPublica CSV (download from https://github.com/propublica/compas-analysis)
        df = pd.read_csv("compas-scores-two-years.csv")
    
    # Create binary classification: high risk if decile_score > 4
    df['predicted_high_risk'] = (df['decile_score'] > 4).astype(int)
    
    return df


def calculate_fairness_metrics(df):
    """Calculate comprehensive fairness metrics by race"""
    metrics = {}
    
    for race in df['race'].unique():
        race_data = df[df['race'] == race]
        
        tp = ((race_data['predicted_high_risk'] == 1) & (race_data['two_year_recid'] == 1)).sum()
        fp = ((race_data['predicted_high_risk'] == 1) & (race_data['two_year_recid'] == 0)).sum()
        tn = ((race_data['predicted_high_risk'] == 0) & (race_data['two_year_recid'] == 0)).sum()
        fn = ((race_data['predicted_high_risk'] == 0) & (race_data['two_year_recid'] == 1)).sum()
        
        metrics[race] = {
            'Total': len(race_data),
            'Base Rate (Actual Recidivism)': race_data['two_year_recid'].mean(),
            'Selection Rate (Predicted High Risk)': race_data['predicted_high_risk'].mean(),
            'True Positive Rate': tp / (tp + fn) if (tp + fn) > 0 else 0,
            'False Positive Rate': fp / (fp + tn) if (fp + tn) > 0 else 0,
            'False Negative Rate': fn / (tp + fn) if (tp + fn) > 0 else 0,
            'Positive Predictive Value': tp / (tp + fp) if (tp + fp) > 0 else 0,
            'Accuracy': (tp + tn) / (tp + fp + tn + fn)
        }
    
    return pd.DataFrame(metrics).T

def visualize_bias(df, metrics_df):
    """Create comprehensive visualization of bias"""
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('COMPAS Racial Bias Audit - Fairness Metrics Analysis', fontsize=16, fontweight='bold')
    
    # Score Distribution
    ax1 = axes[0, 0]
    for race in df['race'].unique():
        race_data = df[df['race'] == race]
        ax1.hist(race_data['decile_score'], bins=10, alpha=0.6, label=race, edgecolor='black')
    ax1.set_title('Risk Score Distribution by Race')
    ax1.legend()
    
    # False Positive Rate
    ax2 = axes[0, 1]
    fpr_data = metrics_df['False Positive Rate']
    ax2.bar(fpr_data.index, fpr_data.values, color=['#FF6B6B', '#4ECDC4'])
    ax2.set_title('False Positive Rate Disparity')
    
    # False Negative Rate
    ax3 = axes[0, 2]
    fnr_data = metrics_df['False Negative Rate']
    ax3.bar(fnr_data.index, fnr_data.values, color=['#FF6B6B', '#4ECDC4'])
    ax3.set_title('False Negative Rate Disparity')
    
    # Selection Rate
    ax4 = axes[1, 0]
    selection_data = metrics_df['Selection Rate (Predicted High Risk)']
    ax4.bar(selection_data.index, selection_data.values, color=['#FF6B6B', '#4ECDC4'])
    ax4.set_title('Predicted High Risk Rate by Race')
    
    # Predictive Parity
    ax5 = axes[1, 1]
    ppv_data = metrics_df['Positive Predictive Value']
    ax5.bar(ppv_data.index, ppv_data.values, color=['#FF6B6B', '#4ECDC4'])
    ax5.set_title('Predictive Accuracy When Flagged High Risk')
    
    # Summary Panel
    ax6 = axes[1, 2]
    ax6.axis('off')
    aa_selection = metrics_df.loc['African-American', 'Selection Rate (Predicted High Risk)']
    cauc_selection = metrics_df.loc['Caucasian', 'Selection Rate (Predicted High Risk)']
    disparate_impact = cauc_selection / aa_selection if aa_selection > 0 else 0
    aa_fpr = metrics_df.loc['African-American', 'False Positive Rate']
    cauc_fpr = metrics_df.loc['Caucasian', 'False Positive Rate']
    fpr_ratio = aa_fpr / cauc_fpr if cauc_fpr > 0 else 0
    
    summary_text = f"""
    KEY FINDINGS:
    
    Disparate Impact Ratio: {disparate_impact:.3f}
    (4/5 rule threshold: 0.800)
    {"❌ FAILS" if disparate_impact < 0.8 else "✓ PASSES"}
    
    FPR Disparity Ratio: {fpr_ratio:.3f}
    (African-American / Caucasian)
    {"❌ SIGNIFICANT DISPARITY" if fpr_ratio > 1.2 else "✓ ACCEPTABLE"}
    
    Equalized Odds:
    TPR Difference: {abs(metrics_df.loc['African-American', 'True Positive Rate'] - metrics_df.loc['Caucasian', 'True Positive Rate']):.3f}
    FPR Difference: {abs(aa_fpr - cauc_fpr):.3f}
    """
    ax6.text(0.1, 0.5, summary_text, fontsize=11, verticalalignment='center',
             family='monospace', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    return fig

def generate_audit_report(df, metrics_df):
    """Generate comprehensive audit report"""
    aa_fpr = metrics_df.loc['African-American', 'False Positive Rate']
    cauc_fpr = metrics_df.loc['Caucasian', 'False Positive Rate']
    aa_selection = metrics_df.loc['African-American', 'Selection Rate (Predicted High Risk)']
    cauc_selection = metrics_df.loc['Caucasian', 'Selection Rate (Predicted High Risk)']
    
    report = f"""
    COMPAS RECIDIVISM ALGORITHM BIAS AUDIT REPORT
    
    EXECUTIVE SUMMARY:
    The audit reveals significant racial bias in the COMPAS risk assessment algorithm,
    with African-American defendants facing substantially higher false positive rates
    and more frequent high-risk classifications compared to Caucasian defendants.
    
    ROOT CAUSES:
    1. Historical Data Bias
    2. Proxy Variables
    3. Lack of Fairness Constraints
    
    REMEDIATION RECOMMENDATIONS:
    Immediate: Suspend sole use of COMPAS, add human review, transparency, oversight.
    Short-term: Retrain with fairness constraints, remove proxy features, adjust thresholds.
    Long-term: Replace predictive policing with needs-based assessment, invest in communities,
               conduct regular audits, develop alternative tools.
    
    TECHNICAL INTERVENTIONS:
    Preprocessing (Reweighing), In-processing (Adversarial debiasing), Post-processing
