import streamlit as st
from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq

load_dotenv()

st.set_page_config(page_title="AI Travel Planner", page_icon="✈️")
st.title("✈️ AI Travel Planner Agent")

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile"
)

destination = st.text_input("Where do you want to travel?")
days = st.number_input("Number of days", min_value=1, max_value=30, value=3)

if st.button("Generate Plan"):
    prompt = f"""
    You are an expert AI Travel Planner.

    Create a detailed {days}-day travel itinerary for {destination}.

    Include:
    - Best places to visit
    - Food recommendations
    - Estimated budget
    - Travel tips
    - Day-wise plan
    """

    with st.spinner("Planning your trip..."):
        response = llm.invoke(prompt)

    st.success("Travel Plan Ready!")
    st.write(response.content)
