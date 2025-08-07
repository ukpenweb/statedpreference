import streamlit as st
import pandas as pd

st.title("Stated Preference Choice Set Generator")

st.write("""
## Logic Behind the Choice Set

This app generates **8 stated preference choice sets** using three key attributes:

- **Time it takes**: ranges from **5 to 45 minutes**
- **Cost**: ranges from **₦100 to ₦500**
- **Arrival uncertainty**: ranges from **±3 to ±10 minutes**

### How Trade-offs Are Created

The system ensures that neither Option A nor B is better in all attributes. This forces the user to consider:
- Faster options may cost more
- Cheaper options may be slower or less reliable

This creates a **realistic trade-off scenario** as used in transport behavior and SP survey design.
""")

# Load choice sets
df = pd.read_csv("choice_sets.csv")

# Display table
st.dataframe(df, use_container_width=True)
