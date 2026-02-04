import pandas as pd
import nltk
import re 
message = pd.read_csv(
    "C:\\Spyder\\NLP\\TOKENIZATION\\spam.csv",sep='\t',encoding="latin-1",names=(["label","message"])
)

message.head()


## Data cleaning and preprocessing 

from nltk.corpus import stopwords 
from nltk.stem.porter import PorterStemmer
ps=PorterStemmer()


message = message.dropna(subset=['message']).reset_index(drop=True)
message['message'] = message['message'].astype(str)
#message['message'] = message['message'].astype(str)

corpus=[]
for i in range(len(message)):
    review = re.sub('[^a-zA-Z]', ' ', message['message'][i])
    review = review.lower()
    review = review.split()
    review = [ps.stem(word) for word in review if word not in stopwords.words('english')]
    review = ' '.join(review)
    corpus.append(review)

print(corpus)








