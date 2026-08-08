from pathlib import Path
import joblib
from sklearn.linear_model import LogisticRegression

X=[
[22,30000,580,1],[25,42000,620,2],[30,55000,680,4],
[35,75000,720,5],[40,90000,760,8],[45,120000,800,10],
[50,100000,780,12],[55,65000,650,15],[28,40000,590,2],
[38,70000,710,6],[60,50000,600,20],[32,48000,630,3]
]
y=[0,0,1,1,1,1,1,1,0,1,0,0]

model=LogisticRegression(max_iter=1000).fit(X,y)
Path("/models").mkdir(exist_ok=True)
joblib.dump({
    "version":"v1.0.0",
    "model":model,
    "features":["age","income","credit_score","tenure"]
},"/models/model.joblib")
print("Model trained and saved.")
