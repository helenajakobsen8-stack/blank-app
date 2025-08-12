import streamlit as st

st.title("Hej, og velkommen til den her hjemmeside")
st.write("Her er nogle spørgsmål ")
navn = st.text_input("Hvad hedder du?")
alder = st.text_input("Hvor gammel er du?")
højde = st.text_input("Hvor høj er du?")
følelse = st.selectbox("Hvordan har du det i dag?", ["Glad", "trist", "Okay", "Træt"])
lyst = st.text_input("Er der noget, du har lyst til lige nu?")

if navn and alder and højde and følelse and lyst:
    st.write("Hej", navn + "!")
    st.write("Du er", alder, "år gammel og", højde, "høj, og du føler dig", følelse + ".")
    st.write("Tak for at fortælle mig at du har lyst til at", lyst + ".")

    if følelse == "trist":
        st.write("Det er helt okay at være trist. Jeg håber, du snart får det bedre ")

if st.button("Gå videre til næste side"):
    st.switch_page("pages/next_page.py")

