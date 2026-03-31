import pandas as pd
import os
df=pd.read_csv("raw_survey_data.csv")
print(df)
df['Area_sqft']=df['Area_sqft'].fillna(0)
df['Location']=df['Location'].str.capitalize()
df=df[df['Status']!='Abandoned']
sizes=[]
for img in df.Image_Name:
    file_path=f"site_images/{img}"
    if os.path.exists(file_path):
        weight=round(os.path.getsize(file_path)/1024,2)
        sizes.append(weight)
    else:
        sizes.append("Missing")
        
df['Image_Size_Kb']=sizes
print(df)
df.to_csv("Clean_Asset_Report_2026.csv", index=False)