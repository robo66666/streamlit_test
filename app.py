import streamlit as st
import pandas as pd
 


df = pd.DataFrame({
  'first column': [1, 2, 3, 4],
  'second column': [10, 20, 30, 40]
})

st.write(df)

st.write("""
# My first app
Hello *world! \n
한글테스트
*** MD 문법도 지원됩니다.***
""")