import streamlit as st
import calendar
from calendar import HTMLCalendar
import datetime

st.set_page_config(page_title='2026 달력', layout='wide')
st.title('2026 달력')

view = st.sidebar.selectbox('보기 방식', ('전체 연도', '월별'))

# simple CSS for calendar tables
_style = '''
<style>
  table {border-collapse: collapse; margin-bottom: 12px;}
  table th {background:#f6f8fa; padding:6px; border:1px solid #ddd}
  table td {padding:10px; text-align:center; border:1px solid #eee}
  table caption {font-weight:700; margin-bottom:6px}
</style>
'''

cal = HTMLCalendar(calendar.SUNDAY)

if view == '전체 연도':
    cols = st.columns(3)
    for i, m in enumerate(range(1, 13)):
        with cols[i % 3]:
            st.markdown(f"### {calendar.month_name[m]} 2026")
            html = cal.formatmonth(2026, m)
            st.markdown(_style + html, unsafe_allow_html=True)
else:
    default_month = 1
    # default to January 2026
    month = st.sidebar.slider('월 선택', 1, 12, default_month)
    st.markdown(f"## {calendar.month_name[month]} 2026")
    html = cal.formatmonth(2026, month)
    st.markdown(_style + html, unsafe_allow_html=True)