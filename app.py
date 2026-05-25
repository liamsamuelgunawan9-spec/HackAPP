import streamlit as st
import phonenumbers
from phonenumbers import geocoder, carrier
import requests

# 1. Set up the web page design
st.set_page_config(page_title="CyberSuite Web", layout="wide")

# 2. Create the web sidebar navigation menu
st.sidebar.title("⚡ CyberSuite Web")
st.sidebar.write("Your educational pentesting toolkit.")
menu = st.sidebar.radio("Select a Tool:", ["🏠 Dashboard", "🔍 Real IP Tracker", "📞 Phone Info Lookup", "🤖 CyberBot Assistant"])

# 🏠 SCREEN 1: Dashboard
if menu == "🏠 Dashboard":
    st.header("Welcome to the CyberSuite Hub")
    st.write("This app is running live through your web browser code configuration.")
    st.metric(label="App Core Engine Status", value="Online & Ready")

# 🔍 SCREEN 2: Real IP Tracker
elif menu == "🔍 Real IP Tracker":
    st.header("Infrastructure & IP Tracker")
    st.write("Analyze public routing data about any IP address or domain safely.")
    
    ip_input = st.text_input("Enter a public IP address (e.g., 8.8.8.8):")
    
    if st.button("Track Infrastructure"):
        if ip_input:
            with st.spinner("Querying network registries..."):
                try:
                    response = requests.get(f"https://ipapi.co/{ip_input}/json/", timeout=5)
                    data = response.json()
                    
                    if "error" in data:
                        st.error(f"API Error: {data.get('reason')}")
                    else:
                        col1, col2 = st.columns(2)
                        with col1:
                            st.success(f"**ISP/Organization:** {data.get('org')}")
                            st.info(f"**City/Region:** {data.get('city')}, {data.get('region')}")
                        with col2:
                            st.info(f"**Country:** {data.get('country_name')}")
                            st.warning(f"**ASN Code:** {data.get('asn')}")
                except Exception as e:
                    st.error(f"Could not connect to registry: {e}")
        else:
            st.warning("Please type an IP address first!")

# 📞 SCREEN 3: Phone Metadata Checker
elif menu == "📞 Phone Info Lookup":
    st.header("Phone Metadata Lookup")
    st.write("Analyze telecom carrier networks and location blocks.")
    
    user_input = st.text_input("Enter phone number (Include country code, e.g., +14155552671):")
    
    if st.button("Analyze Number"):
        if user_input:
            try:
                parsed_num = phonenumbers.parse(user_input, None)
                if phonenumbers.is_valid_number(parsed_num):
                    loc = geocoder.description_for_number(parsed_num, "en")
                    comp = carrier.name_for_number(parsed_num, "en")
                    
                    st.success(f"Registered Location: {loc if loc else 'Unknown Area'}")
                    st.info(f"Network Carrier: {comp if comp else 'Unknown Telecom'}")
                else:
                    st.error("This doesn't look like a valid international configuration.")
            except Exception as e:
                st.error(f"Error reading dataset: {e}")

# 🤖 SCREEN 4: AI CyberBot Assistant
elif menu == "🤖 CyberBot Assistant":
    st.header("CyberBot Educational AI")
    st.write("Ask me how any pentesting command works, or drop log lines here to translate them.")
    st.text_input("Ask CyberBot something (e.g., 'What does dirb look for?'):")
    st.button("Send to AI")