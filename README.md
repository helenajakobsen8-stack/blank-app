import streamlit as st

st.title("Velkommen til min app!")
st.write("Hej, jeg stiller lige et par spørgsmål 😊")

navn = st.text_input("Hvad hedder du?")
alder = st.text_input("Hvor gammel er du?")
følelse = st.text_input("Hvordan har du det?")
lyst = st.text_input("Er der noget, du har lyst til lige nu?")

if navn and alder and følelse and lyst:
    st.write("Hej", navn + "!")
    st.write("Du er", alder, "år gammel, og du føler dig", følelse + ".")
    st.write("Du har lyst til:", lyst + ".")

    if følelse == "trist":
        st.write("Det er helt okay at være trist. Jeg håber, du snart får det bedre 💙")