import streamlit as st
import pandas as pd
from supabase import create_client
url="https://sfgrgsnsnlyqyxaavgeh.supabase.co"
key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InNmZ3Jnc25zbmx5cXl4YWF2Z2VoIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODA1MzkwNjgsImV4cCI6MjA5NjExNTA2OH0.z2g_gFPaWvWoBVhxf56AIuVKhcI6onjO2yT75mtB2O4"
supabase=create_client(url,key)
page=st.sidebar.radio("Select Page",["Student","Admin"])
#Student page
if page=="Student":
    st.title("Exam Room Finder")
    rollno=st.text_input("Enter Roll Number")
    if st.button("Search"):
        try:
            result=(
                supabase.table("find_exam_rooms").select("*").eq("rollno",rollno).execute()
            )
            if result.data:
                data=result.data[0]
                st.success("Exam Details Found")
                st.write(f"Room Number:{data['roomno']}")
                st.write(f"Building Name:{data['buildingno']}")
            else:
                st.error("Roll no not found")
        except Exception as e:
            st.error(f"error:{e}")  
#admin page
elif page=="Admin":
    st.title("Admin Upload")
    upload_file=st.file_uploader("Upload Excel File",type="xlsx")
    if upload_file:
        df=pd.read_excel(upload_file)
        st.subheader("Preview")
        st.dataframe(df)
        if st.button("Upload Data"):
            try:
                records=df.fillna("").to_dict(orient="records")
                supabase.table("find_exam_rooms").insert(records).execute()
                st.success(f"{len(records)} uploades Successfully!")
            except Exception as e:
                st.error(f"upload error:{e}")

