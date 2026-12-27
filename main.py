import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

def graph(dataframe):
    col1, col2, col3 = st.columns([1, 2, 1])

    columns = list(dataframe.columns)
    for i in range(len(columns)):
        for j in range(i):
            if (pd.api.types.is_string_dtype(dataframe[columns[i]]) 
    and pd.api.types.is_numeric_dtype(dataframe[columns[j]])):
                fig, ax = plt.subplots(figsize = (5,4))
                plot_df = dataframe[[columns[i], columns[j]]].dropna()

                ax.bar(plot_df[columns[i]], plot_df[columns[j]])
                ax.set_xlabel(columns[i])
                ax.set_ylabel(columns[j])
                ax.tick_params(axis='x', labelrotation=90)
                
                with col1:
                    st.pyplot(fig, width="content")

                plt.close(fig)
            if (pd.api.types.is_string_dtype(dataframe[columns[j]]) 
    and pd.api.types.is_numeric_dtype(dataframe[columns[i]])):
                fig, ax = plt.subplots(figsize = (5,4))
                plot_df = dataframe[[columns[i], columns[j]]].dropna()

                ax.bar(plot_df[columns[i]], plot_df[columns[j]])
                ax.set_xlabel(columns[j])
                ax.set_ylabel(columns[i])
                ax.tick_params(axis='x', labelrotation=90)
                st.pyplot(fig, width="content")
                
                with col2:
                    st.pyplot(fig, width="content")
                plt.close(fig)

            
            fig, ax = plt.subplots(figsize = (5,4))
            plot_df = dataframe[[columns[i], columns[j]]].dropna()
            ax.scatter(x=plot_df[columns[i]], y=plot_df[columns[j]])
            ax.set_xlabel(columns[i])
            ax.set_ylabel(columns[j])
            ax.tick_params(axis='x', labelrotation=90)
            with col3:
                st.pyplot(fig, width="content")
            plt.close(fig)








st.set_page_config(
    page_title="My AI App",
    # page_icon="🤖",
    layout="wide"
)
st.title('Data Explorer')
data_file = st.file_uploader('Browse the CSV file')
col1, col2 = st.columns(2)

if data_file:
    df = pd.read_csv(data_file, index_col =0)
    columns = list(df.columns)
   
    #showing main dataframe
    st.subheader('The DataFrame')
    st.write(df.head(10))
    # showing df dimensions
    st.write('The Shape of the given csv file is ')
    st.text(df.shape)

    #the missing values are 
    if len(df[df.isnull().any(axis=1)])>0:

        st.subheader("The Rows with missing values")
        st.write(df[df.isnull().any(axis=1)])

    #the duplicate rows
    if df.duplicated().sum()>0:
        st.subheader("The duplicate Rows")
        st.write(df[df.duplicated(keep = False)])
    st.subheader('The Description of the DataFrame')
    st.write(df.describe())
    
    st.write(df.median(numeric_only=True).rename('Median').T)
    graph(df)











