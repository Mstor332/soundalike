import streamlit as st
import httpx

st.title("Soundalike")
st.write("Find songs that sound like ur favourite song!")

song = st.text_input("Song name")

if st.button("Search"):
    try:
        response = httpx.get("http://127.0.0.1:5000/recommend", params={"song": song}, timeout=5)
        response.raise_for_status()

        data = response.json()
        searched = data["searched"]

        st.subheader(f"Results for {searched['name']} by {searched['artists']}")

        for rec in data["recommendations"]:
            st.write(f"{rec['name']} - {rec['artists']}")

    except httpx.HTTPStatusError:
        st.error(response.json()["error"])
    except httpx.requestError:
        st.error("Could not contact the API. Check if its running.")




