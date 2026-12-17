import httpx
import streamlit as st

st.title("Soundalike")
st.write("Find songs that sound like ur favourite song!")

text = st.text_input("Search for a song or artist")

if text:
    try:
        response = httpx.get("http://127.0.0.1:5000/search", params={"q": text}, timeout=5)
        response.raise_for_status()
        results = response.json()

        if len(results) == 0:
            st.info("No songs found. Try another search.")
        else:
            labels = []
            for result in results:
                labels.append(f"{result['name']} - {result['artists']}")

            choice = st.selectbox("Choose a song", labels)
            chosen = results[labels.index(choice)]

            if st.button("Recommend"):
                response = httpx.get("http://127.0.0.1:5000/recommend", params={"id": chosen["id"]}, timeout=5)
                response.raise_for_status()

                data = response.json()
                searched = data["searched"]

                st.subheader(f"Results for {searched['name']} by {searched['artists']}")

                for rec in data["recommendations"]:
                    st.write(f"{rec['name']} - {rec['artists']}")

    except httpx.HTTPStatusError:
        st.error(response.json()["error"])
    except httpx.RequestError:
        st.error("Could not contact the API. Is it running?")