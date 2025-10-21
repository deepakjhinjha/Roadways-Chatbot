import streamlit as st
import re
from datetime import datetime, timedelta

# 🚍 Mock bus database
MOCK_BUS_DB = {
    ("Jaipur", "Delhi"): [
        {"operator": "RSRTC", "departure": "06:00 AM", "arrival": "12:30 PM", "type": "AC Sleeper", "price": "₹550"},
        {"operator": "Volvo Travels", "departure": "08:00 AM", "arrival": "02:00 PM", "type": "Volvo AC", "price": "₹620"},
        {"operator": "Express Line", "departure": "10:00 AM", "arrival": "04:30 PM", "type": "Non-AC Seater", "price": "₹400"},
        {"operator": "GreenBus", "departure": "01:00 PM", "arrival": "07:00 PM", "type": "AC Seater", "price": "₹480"},
        {"operator": "Night Rider", "departure": "09:00 PM", "arrival": "03:30 AM", "type": "Sleeper", "price": "₹530"},
        {"operator": "SpeedLine", "departure": "11:00 PM", "arrival": "05:00 AM", "type": "Volvo AC", "price": "₹600"},
    ],
    ("Udaipur", "Jodhpur"): [
        {"operator": "RSRTC", "departure": "07:00 AM", "arrival": "01:00 PM", "type": "AC Seater", "price": "₹450"},
        {"operator": "Desert Travels", "departure": "09:00 AM", "arrival": "03:00 PM", "type": "Sleeper", "price": "₹500"},
        {"operator": "Royal Bus", "departure": "05:00 PM", "arrival": "11:00 PM", "type": "Volvo AC", "price": "₹650"},
    ]
}

# 🧠 Extract cities from user input
def extract_cities(text):
    match = re.search(r"(?:from|for)\s+(\w+)\s+(?:to)\s+(\w+)", text.lower())
    if match:
        return match.group(1).capitalize(), match.group(2).capitalize()
    return None, None

# 🚍 Get buses from mock DB
def get_buses(source, destination, page=1, per_page=3):
    key = (source, destination)
    all_buses = MOCK_BUS_DB.get(key, [])
    start = (page - 1) * per_page
    end = start + per_page
    return all_buses[start:end], len(all_buses)

# 🗣 Format bus info
def format_bus_info(buses, source, destination, date):
    if not buses:
        return f"Sorry, no buses found from {source} to {destination} on {date}."
    reply = f"🚌 **Buses from {source} to {destination} on {date}:**\n\n"
    for bus in buses:
        reply += f"- **{bus['operator']}** | {bus['type']} | Departs at {bus['departure']} | Arrives by {bus['arrival']} | Fare: {bus['price']}\n"
    return reply

# 🖥️ Streamlit UI setup
st.set_page_config(page_title="Roadways Chatbot", page_icon="🚌")
st.title("🚌 Roadways Chatbot")
st.write("Ask me anything related to roadways, transport, or traffic!")

# 💬 Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "page" not in st.session_state:
    st.session_state.page = 1

# 📅 Date picker
selected_date = st.date_input("Select travel date:", value=datetime.today(), min_value=datetime.today(), max_value=datetime.today() + timedelta(days=30))
formatted_date = selected_date.strftime("%d-%b-%Y")

# 📝 User input
user_input = st.text_input("You:")

if user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    source, destination = extract_cities(user_input)
    if source and destination:
        buses, total = get_buses(source, destination, page=st.session_state.page)
        bot_reply = format_bus_info(buses, source, destination, formatted_date)

        # Pagination control
        if total > st.session_state.page * 3:
            if st.button("Show more buses"):
                st.session_state.page += 1
        else:
            st.session_state.page = 1  # Reset if no more pages
    else:
        bot_reply = "Please ask in the format: 'Show me buses from [city] to [city]'"

    st.session_state.chat_history.append({"role": "bot", "content": bot_reply})

# 💬 Display chat history
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.write("You:", msg["content"])
    else:
        st.markdown(msg["content"])
