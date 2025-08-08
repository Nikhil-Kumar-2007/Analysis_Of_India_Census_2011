import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title = 'india_census_2011', layout = 'wide')

census = pd.read_csv('india-districts-census-2011.csv')
latlong = pd.read_csv('district wise centroids.csv')
cols = ['District code', 'District name', 'Population', 'Male', 'Female', 'Literate', 'Male_Literate', 'Female_Literate', "Housholds_with_Electric_Lighting", 
        "Households_with_Internet", "Households_with_Computer", "Rural_Households", "Urban_Households", "Households", "Literate_Education", "Illiterate_Education"
        , "Total_Education", "Households_with_Television", "Households_with_Telephone_Mobile_Phone",
        "Total_Power_Parity"]
census = census[cols]
census_2011 = latlong.merge(census, left_on = 'District', right_on = 'District name', how = 'inner')
census_2011.drop(columns = ['District name'], inplace = True)
census_2011['gender_ratio'] = round((census_2011['Female'] / census_2011['Male']) * 100)
census_2011['literacy_rate'] = round((census_2011['Literate'] / census_2011['Population']) * 100)
census_2011['Households_with_Computer_mobile_telephone_television'] = census_2011['Households_with_Computer'] + census_2011['Households_with_Television'] + census_2011['Households_with_Telephone_Mobile_Phone'] 
census_2011['Rural_Urban_ratio'] = round((census_2011['Rural_Households'] / census_2011['Urban_Households']) * 100)
census_2011.drop(columns = ['Male', 'Female', 'Male_Literate', 'Female_Literate', "Households_with_Computer", "Rural_Households", "Urban_Households", 
       "Literate_Education", "Illiterate_Education" , "Total_Education", "Households_with_Television", "Households_with_Telephone_Mobile_Phone"], inplace = True)
census_2011.rename(columns = {'Population' : 'Total Population', 'Literate' : 'Literate Population', 'Housholds_with_Electric_Lighting' : 'Housholds With Electric Lighting', 
                         'Households_with_Internet' : 'Households With Internet', 'Households' : 'Total Households', 'Total_Power_Parity' : 'Total Power Parity', 
                         'gender_ratio' : 'Gender Ratio', 'literacy_rate' : 'Literacy Rate', 'Rural_Urban_ratio' : 'Rural Urban Ratio', 
                         'Households_with_Computer_mobile_telephone_television' : 'Households With Computer Mobile Television', 'Households' : 'Total Households'},
                         inplace = True)

list_of_states = census_2011['State'].unique().tolist()
list_of_states.insert(0, 'Overall India')
list_of_parameter = sorted(census_2011.columns[5:])

st.sidebar.title('India Census 2011')
selected_state = st.sidebar.selectbox('Select State',list_of_states)
primary_parameter = st.sidebar.selectbox('Select Primary Parameter', list_of_parameter)
secondary_parameter = st.sidebar.selectbox('Select Secondary Parameter', list_of_parameter)
plot = st.sidebar.button('Plot Graph')
label_text = primary_parameter + ' and ' + secondary_parameter if primary_parameter != secondary_parameter else primary_parameter
if plot:
    st.text(f'graph of {selected_state} with filters ' + label_text)
    st.text('size represents :- {}'.format(primary_parameter))
    st.text('color represents :- {}'.format(secondary_parameter))
    if selected_state == 'Overall India':
        fig = px.scatter_map(census_2011, lat = 'Latitude', lon = 'Longitude', zoom = 3, size = primary_parameter, color = secondary_parameter, hover_name = 'State', map_style = 'carto-positron')
    else:    
        state_census_2011 = census_2011[census_2011['State'] == selected_state]
        fig = px.scatter_map(state_census_2011, lat = 'Latitude', lon = 'Longitude', zoom = 5, size = primary_parameter, color = secondary_parameter, hover_name = 'District', map_style = 'carto-positron')
    st.plotly_chart(fig, use_container_width = True, theme = None)    

    

