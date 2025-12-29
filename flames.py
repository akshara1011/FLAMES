import streamlit as st

st.title("🔥 FLAMES Game 🔥")

# Input names
name1 = st.text_input("Enter first name").lower().replace(" ", "")
name2 = st.text_input("Enter second name").lower().replace(" ", "")

if st.button("Check Relationship"):
    if name1 == "" or name2 == "":
        st.warning("Please enter both names!")
    else:
        # Convert names to lists
        a = list(name1)
        b = list(name2)

        # Remove common characters
        for i in a.copy():
            if i in b:
                a.remove(i)
                b.remove(i)

        # Count remaining characters
        n = len(a + b)

        # FLAMES logic
        s = "flames"

        while len(s) != 1:
            i = n % len(s) - 1
            if i == -1:
                s = s[:len(s)-1]
            else:
                s = s[i+1:] + s[:i]

        # Result mapping
        result = {
            'f': "Friends 🤝",
            'l': "Love ❤️",
            'a': "Affection 😊",
            'm': "Marriage 💍",
            'e': "Engaged 💑",
            's': "Siblings 👨‍👩‍👧‍👦"
        }

        st.success(f"Relationship Result: **{result[s]}**")