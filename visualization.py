import streamlit as st
import pandas as pd
import plotly.express as px


def visualization_page(dataset):

    st.title("📊 Laptop Analytics Dashboard")

    st.write("Interactive visualization of the laptop dataset.")

    st.markdown("---")


    # KPI CARDS

    total_laptops = len(dataset)
    average_price = dataset["Price"].mean()
    average_ram = dataset["Ram"].mean()
    top_brand = dataset["Company"].mode()[0]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("💻 Total Laptops", total_laptops)

    with col2:
        st.metric(
            "💰 Average Price",
            f"₹ {average_price:,.0f}"
        )

    with col3:
        st.metric(
            "🧠 Average RAM",
            f"{average_ram:.1f} GB"
        )

    with col4:
        st.metric(
            "🏢 Most Popular Brand",
            top_brand
        )

    st.markdown("---")
    st.write("Rreached Model Performace Section")

    st.subheader("🎯 Actual Price vs Predicted Price")

    try: 
        comparison = pd.read_csv("prediction_comparison.csv")
        st.success (" ")
    except Exception as e :
        st.error(e)
        st.stop()

    

    fig = px.scatter(
        comparison,
        x="Actual Price",
        y="Predicted Price",
        color="Actual Price",
        title="Actual vs Predicted Laptop Prices"
    )
    

    fig.add_shape(
        type="line",
        x0=comparison["Actual Price"].min(),
        y0=comparison["Actual Price"].min(),
        x1=comparison["Actual Price"].max(),
        y1=comparison["Actual Price"].max(),
        line=dict(
            color="red",
            width=3,
            dash="dash"
        )
    )

    fig.update_layout(
        template="plotly_white",
        height=550,
        title_x=0.5,
        xaxis_title="Actual Price (₹)",
        yaxis_title="Predicted Price (₹)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        """
        The red dashed line represents perfect predictions.
        Points closer to the line indicate higher prediction accuracy.
        """
    )   

    st.markdown("---")

    # COMPANY AVERAGE PRICE

    st.subheader("🏢 Average Laptop Price by Company")

    company_price = (
        dataset
        .groupby("Company")["Price"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig = px.bar(
        company_price,x="Company",y="Price",
        color="Company",
        text_auto=".0f",
        color_discrete_sequence=px.colors.qualitative.Bold,
        title="Average Price of Each Company"

    )

    fig.update_layout(height=500)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # PRICE DISTRIBUTION

    st.subheader("💰 Price Distribution")

    fig = px.histogram(

        dataset,x="Price",nbins=30,
        color_discrete_sequence= ["#F59E0B"],
        
        title="Distribution of Laptop Prices"

    )

    fig.update_layout(height=500)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # RAM VS PRICE

    st.subheader("🧠 RAM vs Laptop Price")

    fig = px.scatter(

        dataset,x="Ram",y="Price",

        color="Company",

        hover_name="Product",
        color_discrete_sequence=px.colors.qualitative.Set2,
        title="Relationship Between RAM and Price"

    )

    fig.update_layout(height=550)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # POPULAR BRANDS

    st.subheader("🏆 Most Popular Laptop Brands")

    brand_count = (
        dataset["Company"]
        .value_counts()
        .reset_index()
    )

    brand_count.columns = [

        "Company","Count"

    ]

    fig = px.pie(

        brand_count,

        names="Company",

        values="Count",

        hole=0.45

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # TOP 10 EXPENSIVE LAPTOPS
 

    st.subheader("💎 Top 10 Most Expensive Laptops")

    top10 = dataset.sort_values(
        "Price",
        ascending=False
    ).head(10)

    st.dataframe(
        top10[
            [
                "Company",
                "Product",
                "Ram",
                "Price"
            ]
        ],
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("🔍 Laptop Finder")

    col1, col2, col3 = st.columns(3)

    with col1:
        company = st.selectbox(
            "Company",
            ["All"] + sorted(dataset["Company"].unique())
        )

    with col2:
        ram = st.selectbox(
            "RAM (GB)",
            ["All"] + sorted(dataset["Ram"].unique().tolist())
        )

    with col3:
        opsys = st.selectbox(
            "Operating System",
            ["All"] + sorted(dataset["OpSys"].unique())
        )


    filtered_data = dataset.copy()

    if company != "All":
        filtered_data = filtered_data[
            filtered_data["Company"] == company
        ]

    if ram != "All":
        filtered_data = filtered_data[
            filtered_data["Ram"] == ram
        ]

    if opsys != "All":
        filtered_data = filtered_data[
            filtered_data["OpSys"] == opsys
        ]


    st.markdown("### 📌 Filter Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Matching Laptops",
            len(filtered_data)
        )

    with col2:

        if len(filtered_data) > 0:
            st.metric(
                "Average Price",
                f"₹ {filtered_data['Price'].mean():,.0f}"
            )
        else:
            st.metric(
                "Average Price",
                "₹ 0"
            )

    with col3:

        if len(filtered_data) > 0:
            st.metric(
                "Average RAM",
                f"{filtered_data['Ram'].mean():.1f} GB"
            )
        else:
            st.metric(
                "Average RAM",
                "0 GB"
            )


    st.markdown("### 💻 Matching Laptops")

    st.dataframe(
        filtered_data,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇ Download Filtered Dataset",
        filtered_data.to_csv(index=False),
        "Filtered_Laptops.csv",
        "text/csv"
    )

    
