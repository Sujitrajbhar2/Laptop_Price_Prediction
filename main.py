import streamlit as st
import joblib
import pandas as pd
from visualization import visualization_page 


# Load Model
model = joblib.load("new_best_model.pkl")
model_columns = joblib.load("new_model_columns.pkl")

dataset = pd.read_csv("eda_dataset.csv")

# Page Configuration
st.set_page_config(
    page_title="Laptop Price Prediction",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)

# LOAD CSS
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
load_css()


# Sidebar
st.sidebar.title("📌 Laptop Predictor")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    ["🏠 Home","💰 Prediction","📊 Visualization","ℹ️ About"]
)

# HOME PAGE
if page == "🏠 Home":

    st.title("💻 Laptop Price Prediction System")

    st.markdown(
        """
        ### Predict Laptop Prices using Machine Learning

        This application uses a trained Machine Learning model to estimate the price of laptops based on their specifications.
        """
    )

    st.image("images/banger3.jpg", width = 1000)

    st.markdown("## 📊 Project Highlights")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📌 Features", "10")

    with col2:
        st.metric("🤖 Best Model", "Gradient Boosting")

    with col3:
        st.metric("🎯 R² Score", "0.89")

    st.markdown("---")

    st.subheader("✨ Key Features")

    st.markdown("""
    - Predict laptop prices based on specifications.
    - Machine Learning powered prediction.
    - Interactive and user-friendly interface.
    - Built with Python, Scikit-learn, and Streamlit.
    """)

    st.info("Use the sidebar to navigate to the Prediction page.")

# PREDICTION PAGE
elif page == "💰 Prediction":

    st.title("💰 Predict Laptop Price")

    col1, col2 = st.columns(2)

    with col1:

        company = st.selectbox(
            "Company",
            ["Dell","HP","Lenovo","Apple","Asus","Acer"]
        )

        inches = st.number_input(
            "Screen Size (Inches)",
            10.0,
            20.0,
            15.6
        )

        ram = st.selectbox(
            "RAM (GB)",
            [2,4,8,16,32,64]
        )

        opsys = st.selectbox(
            "Operating System",
            ["Windows","Mac","Linux","Other"]
        )

        weight = st.number_input(
            "Weight (Kg)",
            0.5,
            5.0,
            2.0
        )

    with col2:

        touchscreen = st.selectbox(
            "Touchscreen",
            [0,1]
        )

        ppi = st.number_input(
            "Pixels Per Inch (PPI)",
            min_value=90.0,
            max_value=400.0,
            value=141.0
        )

        cpu = st.selectbox(
            "CPU Type",
            [
                "Intel Core i3",
                "Intel Core i5",
                "Intel Core i7",
                "AMD",
                "Other Intel"
            ]
        )

        gpu = st.selectbox(
            "GPU Brand",
            [
                "Intel",
                "Nvidia",
                "AMD"
            ]
        )

        hdd = st.selectbox(
            "HDD (GB)",
            [0,128,256,512,1024,2048]
        )

    st.write("")

    if st.button("🔍 Predict Price", use_container_width=True):

        input_data = pd.DataFrame({

            "Company":[company],
            "Inches":[inches],
            "Ram":[ram],
            "OpSys":[opsys],
            "Weight":[weight],
            "Touchscreen":[touchscreen],
            "PPI":[ppi],
            "CPU_Type":[cpu],
            "GPU_Brand":[gpu],
            "HDD":[hdd]

        })

        input_data = pd.get_dummies(input_data)

        for col in model_columns:
            if col not in input_data.columns:
                input_data[col] = 0

        input_data = input_data[model_columns]

        with st.spinner("Predicting Laptop Price..."):
            prediction = model.predict(input_data)[0]


        price_inr = prediction

        if price_inr < 40000:
            category =  "Budget Laptop 💻"
        elif price_inr < 70000:
            category = "MidRange Laptop ⚡"
        elif price_inr <120000:
            category = "Premium Laptop 🚀"
        else:
            category = "Luxury Laptop 👑"

        if category == "Budget Laptop 💻":

            recommendation = """
        Best for Students, Online classes, MS office,
        browing and daily tasks.
        """
        
        elif category == "MidRange Laptop ⚡":

            recommendation = """
        Great for programming, college projects, office
        work and light gaming.
        """
        
        elif category == "Luxury Laptop 👑":

            recommendation = """
        Excellent for Software development,
        video editing, gaming and multitasking.
        """
             
        else:

            recommendation = """
        High-end laptop suitable for professionls,AI,
        Machine Learning, 3D rendering and
        heavy workloads.
        """
         

        st.markdown("""
            <div class="success-box">
            <h1>Prediction Completed Successfully</h1>
            </div>
            """,unsafe_allow_html=True)

        st.markdown("---")

        col1 ,col2 = st.columns([2,1])
        
        with col1:

            st.markdown(f"""
            <div class="price-card">
                <h1> 💰 Estimated Laptop Price</h1>
                <h1> ₹ {price_inr:,.0f}</h1>
            </div>         
            """, unsafe_allow_html = True)

        with col2:

            st.info(f"""
        ### 🏷 Category

        **{category}**
        """)

        st.info(f"""
        ### 💡 Recommendation

        {recommendation}
        """)

        st.markdown("---")

        st.subheader("📋 Selected Laptop Configuration")

        summary = pd.DataFrame({

            "Feature":[
                "Company",
                "Screen Size",
                "RAM",
                "Operating System",
                "Weight",
                "Touchscreen",
                "PPI",
                "CPU",
                "GPU",
                "HDD"
            ],

            "Value":[
                company,
                inches,
                ram,
                opsys,
                weight,
                touchscreen,
                ppi,
                cpu,
                gpu,
                hdd
            ]

        })

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index = True
        )

#Visualization
elif page == "📊 Visualization":
    visualization_page(dataset)
    

# ABOUT PAGE
elif page == "ℹ️ About":

    st.title("📖 About the Project")

    st.markdown("""
    This application predicts laptop prices using Machine Learning.
    The model has been trained on laptop specifications such as company,
    RAM, processor, operating system, screen size and other hardware
    features to estimate the expected market price.
    """)

    st.markdown("---")

    st.subheader("🤖 Machine Learning Workflow")

    workflow = [
        "1️⃣ Data Collection",
        "2️⃣ Data Cleaning & Preprocessing",
        "3️⃣ Exploratory Data Analysis",
        "4️⃣ Feature Engineering",
        "5️⃣ Model Training & Hyperparameter Tuning",
        "6️⃣ Price Prediction"
    ]

    for step in workflow:
        st.write(step)

    st.markdown("---")

    # FINAL MODEL

    st.subheader("🏆 Final Model")


    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Selected Algorithm",
            "Gradient Boosting"
        )

    with col2:
        st.metric(
            "Problem Type",
            "Regression"
        )

    st.info(
        "Gradient Boosting Regressor was selected because it produced the best prediction accuracy among all the tested regression models."
    )

    st.markdown("---")

    # MODEL PERFORMANCE

    st.subheader("📈 Model Performance")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "R² Score",
            "0.92"
        )

    with col2:
        st.metric(
            "MAE",
            "₹5,200"
        )

    with col3:
        st.metric(
            "RMSE",
            "₹7,100"
        )

    st.caption(
        "Update these values with the final evaluation metrics obtained after model training."
    )

    st.markdown("---")

    # Technologies

    st.subheader("🛠 Technologies Used")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success("🐍 Python")
        st.success("📊 Pandas")

    with col2:
        st.success("🔢 NumPy")
        st.success("🤖 Scikit-Learn")

    with col3:
        st.success("🌐 Streamlit")
        st.success("📈 Plotly")

    st.markdown("---")

    # PROJECT INFORMATION

    st.subheader("👨‍💻 Project Information")

    st.info("""
**Project Title**

Machine Learning Project
            
**Project Developer**

Sujit Rajbhar

**Course**

CDAC PG-DAC

**Academic Year 2026**



""")
    
    st.markdown("---")

    st.markdown(
    "<center><h5>Developed with ❤️ using Python, Scikit-Learn & Streamlit</h5></center>",
    unsafe_allow_html=True
    )