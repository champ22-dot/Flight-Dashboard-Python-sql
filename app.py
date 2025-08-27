import streamlit as st
from mybd import mydb

# pip install streamlit

st.sidebar.title ("flights analysis")

# python -m streamlit run app.py

choice = st.sidebar.selectbox("Menu", ["select one", "check Flight", "Analysis"])

if choice == "check Flight":
    st.title("check Flight")
    
    db = mydb()
    data = db.get_cities()
    print(data)

    dest = db.get_destination_cites()
    print(dest)

    
    col1, col2 = st.columns(2)

    with col1:
        source = st.selectbox("source", data)

    with col2:
        destination = st.selectbox("Destination", dest)

    if st.button("Check flights"):
        
        db.get_flights_data(source, destination)




elif choice == "Analysis":
    st.title("Flight Analysis")

else:
    pass
