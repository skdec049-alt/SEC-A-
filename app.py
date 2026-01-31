import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(page_title="Student Attendance Portal", layout="wide")

st.title("📊 Student Attendance Interface")
st.markdown("Search for total attendance records from the CSE Section A sheet.")

# Load the data
@st.cache_data
def load_data():
    df = pd.read_csv('CSESECAL.csv')
    # Clean up names and handle missing values
    df['Student Name'] = df['Student Name'].fillna("Unknown")
    return df

df = load_data()

# Sidebar Search
st.sidebar.header("Search Filters")
search_query = st.sidebar.text_input("Enter Student Name:", "")

if search_query:
    # Filter data based on search
    filtered_df = df[df['Student Name'].str.contains(search_query, case=False, na=False)]
    
    if not filtered_df.empty:
        st.subheader(f"Results for '{search_query}'")
        
        # Display key metrics
        for index, row in filtered_df.iterrows():
            with st.container():
                col1, col2 = st.columns([3, 1])
                col1.write(f"**Name:** {row['Student Name']}")
                col2.metric("Total Attendance", f"{row['TOTAL']}")
                st.divider()
                
        # Show detailed table
        st.write("### Detailed Records")
        st.dataframe(filtered_df[['Sl. No', 'Student Name', 'Branch', 'TOTAL']], use_container_width=True)
    else:
        st.warning("No students found with that name.")
else:
    st.info("👈 Enter a name in the sidebar to view total attendance.")
    
# Option to download the summary
st.sidebar.download_button(
    label="Download Totals as CSV",
    data=df[['Student Name', 'TOTAL']].to_csv(index=False),
    file_name="attendance_summary.csv",
    mime="text/csv"
)