import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

st.title("Hello")
st.header("This is streamlit")
st.subheader("A")
st.text("T")
st.code(" a = 123\n" 
        "import pandas \n"\
            "plt.show()")
st.markdown("---")
st.header("Data")

df = pd.read_csv('https://raw.githubusercontent.com/ArtMarciano/datasets/refs/heads/main/tips.csv')
st.dataframe(df)

tip_range = st.sidebar.slider("Filter by tip amount", min_value = 0.0, max_value = 15.0, value = 5.0)

filtered_df = df[df['tip'] <= tip_range]
st.write(f"Showing {len(filtered_df)} rows")

st.dataframe(filtered_df)

day = st.sidebar.selectbox('Day of the Week', ('All', 'Thur','Fri', 'Sat', 'Sun'))
if day != 'All':
    filtered_df = filtered_df[filtered_df['day'] == day]

fig , ax = plt.subplots()
ax.hist(filtered_df['tip'], bins = 15, color = 'steelblue', alpha = 0.7)
ax.set_xlabel('Tip amount ($)')
ax.set_ylabel('Count')
ax.set_title('Distribution of Tips')
st.pyplot(fig)

st.markdown('---')
st.subheader('Summary')

col1, col2, col3 = st.columns(3)
col1.metric(label = 'Total Rows', value = len(filtered_df))
col2.metric(label = 'Average Tip', value = f'${filtered_df['tip'].mean():.2f}')
col3.metric(label = 'Average Bill', value =f'${filtered_df['total_bill'].mean():.2f}')

st.markdown('---')
st.subheader('Charts')

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.write('Tip Distribution')
    fig1, ax1 = plt.subplots()
    ax1.hist(filtered_df['tip'],bins = 15, color = 'blue', alpha = 0.7)
    ax1.set_xlabel('Tip ($)')
    st.pyplot(fig1)
with chart_col2:
    st.write('Bill Distribution')
    fig2, ax2 = plt.subplots()
    ax2.hist(filtered_df['total_bill'],bins = 15, color = 'red', alpha = 0.7)
    ax2.set_xlabel('Total Bill($)')
    st.pyplot(fig2)