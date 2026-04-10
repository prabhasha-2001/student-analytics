import streamlit as st
import pandas as pd
from utils import calculate_grades, train_ml_model
from charts import plot_subject_averages, plot_student_performance

#set up the Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["Home", "Student Analysis", "Subject Analysis", "Insights"])
pass_mark = st.sidebar.slider("Set Pass Mark", 0, 100, 40)

st.title("IT Student Analytics Dashboard")

#upload File
uploaded_file = st.file_uploader("Upload your student CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df = calculate_grades(df, pass_mark)
    model = train_ml_model(df, pass_mark)

    if page == "Home":
        st.subheader("Class Summary")
        st.write(df)
        # download button
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Results", csv, "results.csv", "text/csv")

    elif page == "Student Analysis":
        st.subheader("Individual Search")
        name = st.selectbox("Select a Student", df['Name'])
        student_data = df[df['Name'] == name]
        
        col1, col2 = st.columns(2)
        col1.metric("Grade", student_data['Grade'].values[0])
        col2.metric("Rank", int(student_data['Rank'].values[0]))
        
        st.pyplot(plot_student_performance(student_data))

        # ML prediction
        st.write(" **Brain Prediction:**")
        pred = model.predict(student_data[['Programming', 'Database', 'Networking', 'WebDev', 'AI']])
        result = "Pass" if pred[0] == 1 else "Fail"
        st.success(f"This student will: {result}")

    elif page == "Subject Analysis":
        st.subheader(" Subject Comparison")
        st.pyplot(plot_subject_averages(df))
        st.write("Correlation (How subjects relate):")
        st.write(df[['Programming', 'Database', 'Networking', 'WebDev', 'AI']].corr())

    elif page == "Insights":
        st.subheader(" Quick Facts")
        topper = df.loc[df['Average'].idxmax()]
        weakest = df.loc[df['Average'].idxmin()]
        
        st.write(f" **Topper:** {topper['Name']} ({topper['Average']}%)")
        st.write(f" **Needs Help:** {weakest['Name']}")
        st.write(f" **Failed Students:** {len(df[df['Grade'] == 'F'])}")