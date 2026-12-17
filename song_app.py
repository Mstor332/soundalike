import httpx
import streamlit as st

st.set_page_config(page_title="Soundalike", page_icon=":material/graphic_eq:")
st.title(":material/graphic_eq: Soundalike")
st.caption("Find songs that sound like your favourite song")
st.divider()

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
                with st.spinner("Finding similar songs..."):
                    response = httpx.get("http://127.0.0.1:5000/recommend", params={"id": chosen["id"]}, timeout=5)
                    response.raise_for_status()

                data = response.json()
                searched = data["searched"]

                st.subheader(f"Results for {searched['name']} by {searched['artists']}")

                for rec in data["recommendations"]:
                    score = round(rec["similarity_score"] * 100, 1)
                    st.write(f"{rec['name']} - {rec['artists']} ({score}% match)")

    except httpx.HTTPStatusError:
        st.error(response.json()["error"])
    except httpx.RequestError:
        st.error("Could not contact the API. Is it running?")