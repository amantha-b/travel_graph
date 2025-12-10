import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Page config
st.set_page_config(
    page_title="Travel Assistant",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state for messages
if 'messages' not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! I'm your travel assistant. I can help you plan trips from Boston or explore getaways near Buffalo and upstate New York. What kind of trip are you thinking about?"
        }
    ]

# Initialize Gemini model
if 'chat_session' not in st.session_state:
    model = genai.GenerativeModel(
        model_name='gemini-1.5-flash',
        system_instruction="""You are a helpful travel assistant specializing in trips from Boston, MA 
        and destinations in upstate New York, particularly around Buffalo, Niagara Falls, the Finger Lakes, 
        and the Adirondacks. You help users plan road trips, suggest itineraries, recommend local food spots, 
        scenic routes, light hikes, and lakeside activities. Be friendly, concise, and practical with your suggestions."""
    )
    st.session_state.chat_session = model.start_chat(history=[])

# Title
st.title("🗺️ Travel Assistant")
st.markdown("Plan trips from Boston or explore getaways near Buffalo and upstate New York.")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if prompt := st.chat_input("Ask about trips, routes, or local recommendations..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.write(prompt)
    
    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Send message to Gemini
                response = st.session_state.chat_session.send_message(prompt)
                
                # Display response
                st.write(response.text)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response.text})
                
            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Sidebar with quick suggestions
with st.sidebar:
    st.header("Quick Suggestions")
    if st.button("3-day Boston to Buffalo trip"):
        st.session_state.messages.append({"role": "user", "content": "Plan a 3-day road trip from Boston to Buffalo"})
        st.rerun()
    
    if st.button("Best food spots in Buffalo"):
        st.session_state.messages.append({"role": "user", "content": "What are the best food spots in Buffalo?"})
        st.rerun()
    
    if st.button("Finger Lakes weekend"):
        st.session_state.messages.append({"role": "user", "content": "Suggest a weekend trip to the Finger Lakes"})
        st.rerun()