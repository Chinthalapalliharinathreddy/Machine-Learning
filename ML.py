#import pandas as pd

#data={
 #   "Hours":[1,2,3,4,5,6],
  #  "Results":["fail","pass","pass","pass","pass","pass"]
#}
#df=pd.DataFrame(data)
#print(df)





#data={
 #   "Hours":[1,2,3,4],
  #  "Result":[0,0,1,1]
#}
#df=pd.DataFrame(data)
#X=df[["Hours"]]
#Y=df["Result"]

#print("Features")
#print(X)
#print()

#print("Labels")
#print(Y)



from sklearn.tree import DecisionTreeClassifier

#X=[[1],[2],[3],[4],[5]] #Feature
#y=["Fail","Fail","Pass","Pass","Pass"] #label 

#model=DecisionTreeClassifier()
#model.fit(X,y)
#print("Model trained successfully")

#prediction=model.predict([[5]])
#print(prediction)
#print("Predicted Successfully")

X=[[2,60],[3,70],[4,80],[5,90],[6,100]]
y=["Fail","Fail","Pass","Pass","Pass"]
model=DecisionTreeClassifier()
model.fit(X,y)
print(model.predict([[5,90]]))

