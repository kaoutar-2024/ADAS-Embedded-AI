import streamlit as st
from model import synthetic, bright_fraction
from time import perf_counter
st.title("Offline Image Analysis")
a=synthetic()
t=perf_counter()
v=bright_fraction(a)
st.image(a, clamp=True, width=300)
st.metric("Bright pixel fraction", f"{v:.1%}")
st.metric("Processing time (ms)", f"{(perf_counter()-t)*1000:.3f}")
