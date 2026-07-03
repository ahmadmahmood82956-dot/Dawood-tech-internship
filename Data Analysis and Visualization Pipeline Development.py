import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
df=pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")
print('data type for all columns:')
df.info()
print('statistics for data')
print(df.describe())
print('missing values for each column are:')
print(df.isnull().sum())
repeated_values_coloumns=['Survived', 'Pclass', 'Sex', 'SibSp', 'Parch', 'Embarked']
for col in repeated_values_coloumns:
    print('The number of unique values in',col ,':',df[col].nunique()) 
categorical_coloumns=['Sex','Pclass','Embarked']
for coloumn in categorical_coloumns:
    sns.countplot(data=df,x=coloumn,palette='Set2')
    plt.ylabel('Number of Passengers')
    plt.xlabel(coloumn)
    plt.title('Passenger count by '+coloumn)
    plt.tight_layout()
    plt.show()              
sns.histplot(data=df,x='Age',bins=5,color='green')
plt.title('Passenger age distribution')
plt.xlabel('age(years)')
plt.ylabel('frequency')
plt.tight_layout()
plt.show()
sns.histplot(data=df,x='Fare',bins=50,color='red')
plt.title('Passenger Fare distribution')
plt.xlabel('Fare')
plt.ylabel('frequency')
plt.tight_layout()
plt.show()
numerical_coloumns=df.select_dtypes(include=['number'])
sns.heatmap(numerical_coloumns.corr(),annot=True,cmap='coolwarm')
plt.title('Correlation of Numerical Features')
plt.tight_layout()
plt.show()                                    
                
