import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from data_pipeline import CrimeDataPipeline
from category_risk_model import CategoryRiskAnalyzer

# Page config
st.set_page_config(
    page_title="Enhanced Crime Risk Dashboard",
    page_icon="🚨",
    layout="wide"
)

@st.cache_data
def load_data():
    pipeline = CrimeDataPipeline()
    analyzer = CategoryRiskAnalyzer()
    try:
        data = pd.read_csv(pipeline.data_dir + '/merged_crime_features.csv')
        return data, pipeline, analyzer
    except:
        st.error("Data not found. Please run data_pipeline.py first.")
        return None, None, None

def main():
    st.title("🚨 Enhanced Crime Risk Detection Dashboard")
    st.markdown("**AI-Powered Category-Specific Crime Risk Assessment**")
    
    # Load data
    data, pipeline, analyzer = load_data()
    if data is None:
        return
    
    # Sidebar
    st.sidebar.header("Dashboard Controls")
    years = sorted(data['year'].unique())
    selected_year = st.sidebar.selectbox("Select Year", years, index=len(years)-1)
    
    # Analyze risks for selected year
    risk_data = analyzer.analyze_risks(selected_year)
    
    # Overview metrics
    st.header("📊 Risk Overview")
    col1, col2, col3, col4 = st.columns(4)
    
    categories = ['womens_safety', 'property_crime', 'fraud_financial', 'police_justice']
    category_names = ["Women's Safety", "Property Crime", "Fraud/Financial", "Police & Justice"]
    
    for i, (category, name) in enumerate(zip(categories, category_names)):
        with [col1, col2, col3, col4][i]:
            high_risk_count = len(risk_data[risk_data[f'{category}_risk'] == '🔴 High Risk'])
            st.metric(f"{name} High Risk Areas", high_risk_count)
    
    # Category-specific analysis
    st.header("🎯 Category-Specific Risk Analysis")
    
    # Risk distribution charts
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=category_names,
        specs=[[{"type": "pie"}, {"type": "pie"}],
               [{"type": "pie"}, {"type": "pie"}]]
    )
    
    colors = ["green", "orange", "red"]
    
    for i, category in enumerate(categories):
        risk_col = f'{category}_risk'
        risk_counts = risk_data[risk_col].value_counts()
        
        row = (i // 2) + 1
        col = (i % 2) + 1
        
        fig.add_trace(
            go.Pie(
                labels=risk_counts.index,
                values=risk_counts.values,
                name=category_names[i],
                marker_colors=colors
            ),
            row=row, col=col
        )
    
    fig.update_layout(height=600, showlegend=True)
    st.plotly_chart(fig, use_container_width=True)
    
    # Top risk areas by category
    st.header("🏆 Top Risk Areas by Category")
    
    col1, col2 = st.columns(2)
    
    with col1:
        selected_category = st.selectbox(
            "Select Risk Category",
            options=categories,
            format_func=lambda x: x.replace('_', ' ').title()
        )
        
        score_col = f'{selected_category}_score'
        risk_col = f'{selected_category}_risk'
        
        top_areas = risk_data.nlargest(10, score_col)[['area', score_col, risk_col]]
        
        fig = px.bar(
            top_areas,
            x=score_col,
            y='area',
            orientation='h',
            color=risk_col,
            color_discrete_map={
                "🟢 Low Risk": "green",
                "🟡 Medium Risk": "orange",
                "🔴 High Risk": "red"
            },
            title=f"Top 10 Areas - {selected_category.replace('_', ' ').title()}"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Risk Scores Table")
        display_data = top_areas.copy()
        display_data.columns = ['Area', 'Risk Score', 'Risk Level']
        st.dataframe(display_data, height=400)
    
    # Area comparison
    st.header("🔍 Area Risk Profile Comparison")
    
    col1, col2 = st.columns(2)
    
    with col1:
        selected_areas = st.multiselect(
            "Select Areas to Compare",
            options=risk_data['area'].unique(),
            default=risk_data.nlargest(3, 'womens_safety_score')['area'].tolist()[:3]
        )
    
    if selected_areas:
        comparison_data = []
        for area in selected_areas:
            area_data = risk_data[risk_data['area'] == area].iloc[0]
            for category in categories:
                comparison_data.append({
                    'Area': area,
                    'Category': category.replace('_', ' ').title(),
                    'Score': area_data[f'{category}_score'],
                    'Risk Level': area_data[f'{category}_risk']
                })
        
        comparison_df = pd.DataFrame(comparison_data)
        
        with col2:
            fig = px.bar(
                comparison_df,
                x='Category',
                y='Score',
                color='Area',
                barmode='group',
                title="Risk Score Comparison"
            )
            fig.update_xaxes(tickangle=45)
            st.plotly_chart(fig, use_container_width=True)
        
        # Risk profile table
        st.subheader("Detailed Risk Profiles")
        pivot_table = comparison_df.pivot(index='Area', columns='Category', values='Score')
        st.dataframe(pivot_table)
    
    # Individual area analysis
    st.header("📍 Individual Area Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        selected_area = st.selectbox("Select Area for Detailed Analysis", risk_data['area'].unique())
        
        if selected_area:
            profile = analyzer.get_area_risk_profile(selected_area, selected_year)
            
            if profile:
                st.subheader(f"Risk Profile: {selected_area}")
                
                # Create radar chart
                categories_display = [cat.replace('_', ' ').title() for cat in categories]
                scores = [profile['categories'][cat]['score'] for cat in categories]
                
                fig = go.Figure()
                
                fig.add_trace(go.Scatterpolar(
                    r=scores,
                    theta=categories_display,
                    fill='toself',
                    name=selected_area
                ))
                
                fig.update_layout(
                    polar=dict(
                        radialaxis=dict(
                            visible=True,
                            range=[0, max(scores) * 1.1]
                        )),
                    showlegend=True,
                    title="Risk Score Radar Chart"
                )
                
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if selected_area:
            st.subheader("Risk Breakdown")
            
            for category in categories:
                cat_data = profile['categories'][category]
                category_name = category.replace('_', ' ').title()
                
                col_a, col_b = st.columns([3, 1])
                with col_a:
                    st.write(f"**{category_name}**")
                with col_b:
                    st.write(cat_data['risk_level'])
                
                # Progress bar
                max_score = max([profile['categories'][cat]['score'] for cat in categories])
                progress = cat_data['score'] / max_score if max_score > 0 else 0
                st.progress(progress)
                st.write(f"Score: {cat_data['score']:.0f}")
                st.write("")
            
            # Recommendations
            recommendations = analyzer.get_recommendations(selected_area, selected_year)
            if recommendations:
                st.subheader("🎯 Recommendations")
                for rec in recommendations:
                    st.write(f"• {rec}")
    
    # Correlation analysis
    st.header("🔗 Risk Category Correlations")
    
    score_cols = [f'{cat}_score' for cat in categories]
    correlation_matrix = risk_data[score_cols].corr()
    
    # Rename columns for display
    correlation_matrix.columns = category_names
    correlation_matrix.index = category_names
    
    fig = px.imshow(
        correlation_matrix,
        text_auto=True,
        aspect="auto",
        color_continuous_scale='RdBu',
        title="Correlation Between Risk Categories"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Export functionality
    st.header("📥 Export Data")
    
    if st.button("Generate Risk Report"):
        # Create summary report
        summary_data = []
        for _, row in risk_data.iterrows():
            summary_data.append({
                'Area': row['area'],
                'Year': row['year'],
                'Womens Safety Risk': row['womens_safety_risk'],
                'Property Crime Risk': row['property_crime_risk'],
                'Fraud Financial Risk': row['fraud_financial_risk'],
                'Police Justice Risk': row['police_justice_risk'],
                'Womens Safety Score': row['womens_safety_score'],
                'Property Crime Score': row['property_crime_score'],
                'Fraud Financial Score': row['fraud_financial_score'],
                'Police Justice Score': row['police_justice_score']
            })
        
        summary_df = pd.DataFrame(summary_data)
        
        # Download link
        csv = summary_df.to_csv(index=False)
        st.download_button(
            label="Download Risk Report CSV",
            data=csv,
            file_name=f"crime_risk_report_{selected_year}.csv",
            mime="text/csv"
        )
    
    # Footer
    st.markdown("---")
    st.markdown("**Enhanced Crime Risk Detection Dashboard** | Category-Specific Risk Analysis")

if __name__ == "__main__":
    main()