import pandas as pd

# Dataset
data = pd.DataFrame({
    'A':[1,1,0,1],
    'B':[0,1,1,0],
    'C':[1,0,1,0],
    'Class':[1,0,1,0]
})

test = {'A':1, 'B':0, 'C':1}

# Simple matching (rule-based)
result = data[
    (data['A']==test['A']) &
    (data['B']==test['B']) &
    (data['C']==test['C'])
]['Class']

print("Prediction:", result.values[0])
