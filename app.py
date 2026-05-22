#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd

#Simulasi dataset sederhana
nilai_str = os.getenv('DATA_NILAI', '85,90,78,92,88')
nilai = list(map(int, nilai_str.split(',')))

data = {'Nilai' : nilai}
df = pd.DataFrame(data)

print('Analisis Data')
print(f"Rata-rata Nilai:{df['Nilai'].mean()}")
print('Selesai')

#simpan CSV
df.to_csv('/app/output/hasil.csv', index=False)
print("hasil disimpan")
print('selesai')


# In[ ]:




