import nltk
corpus=""" Hello welcome back to my channel.
           I am krish nayak from ineuron"""
print(corpus)  

## Tokenization 
 ### Sentence ---> paragraphs 
    
from nltk.tokenize import sent_tokenize
document=sent_tokenize(corpus)
print(document)

for sentence in document:
    print(sentence)


## Tokenization

  ### paragraph-->words
  ### sentence--->words 
  
from nltk.tokenize import word_tokenize

word=word_tokenize(corpus)
print(word)


for sentence in document:
    print(word_tokenize(sentence))


corpus1=""" If you’re unsure of which datasets/models you’ll need, 
            you can install the “popular” subset of NLTK data, 
            on the command line type
 
        """ 
        
from nltk.tokenize import wordpunct_tokenize

doc=word_tokenize(corpus1)
print(doc)


## treebankwordtokenize 

from nltk.tokenize import TreebankWordTokenizer

tokenizer=TreebankWordTokenizer()

tokenizer.tokenize(corpus)  ### the fullstop will be not seprate along the with word 







## Stemming
       ## --> Stemming is the process of reducing a word to its word stem that affixes to suffixes and prefixes or to the roots of words known as a lemma. Stemming is important in natural language understanding (NLU) and natural language processing (NLP).

## Classification Problem
## Comments of product is a positive review or negative review
## Reviews----> eating, eat,eaten [going,gone,goes]--->go

words=["eating","eats","eaten","writing","writes","programming","programs","history","finally","finalized"] 

   ## PorterStemmer

from nltk.stem import PorterStemmer
stemming=PorterStemmer()
for word in words:
    print(word+"---->"+stemming.stem(word))

stemming.stem('congratulation')

stemming.stem('sitting') 

   ## RegexpStemmer class 
       
       ## --> NLTK has RegexpStemmer class with the help of which we can easily implement Regular Expression Stemmer algorithms. It basically takes a single regular expression and removes any prefix or suffix that matches the expression. Let us see an example   

from nltk.stem import RegexpStemmer 

reg_stemmer=RegexpStemmer('ing$|s$|e$|able$', min=4)

reg_stemmer.stem('eating') 

reg_stemmer.stem('ingeating') 

     ## Snowball Stemmer
        ## --> It is a stemming algorithm which is also known as the Porter2 stemming algorithm as it is a better version of the Porter Stemmer since some issues of it were fixed in this stemmer.

from nltk.stem import SnowballStemmer

snowballsstemmer=SnowballStemmer('english')

for word in words:
    print(word+"---->"+snowballsstemmer.stem(word))  
    

## comparison between the poterstemer vs snowballstemer  

stemming.stem("fairly"),stemming.stem(" sportingly")

snowballsstemmer.stem("fairly"),snowballsstemmer.stem("sportingly")  ## her we can see that their is far better result then the poststemmer 
                                                                        ## but also some problem with some othe words 


### Wordnet Lemmatizer
    ## --> Lemmatization technique is like stemming. The output we will get after lemmatization is called ‘lemma’, which is a root word rather than root stem, the output of stemming. After lemmatization, we will be getting a valid word that means the same thing.

     ## --> NLTK provides WordNetLemmatizer class which is a thin wrapper around the wordnet corpus. This class uses morphy() function to the WordNet CorpusReader class to find a lemma. Let us understand it with an example −




## Q&A,chatbots,text summarization
from nltk.stem import WordNetLemmatizer
lemmatizer=WordNetLemmatizer()
'''
POS- Noun-n
verb-v
adjective-a
adverb-r
'''
lemmatizer.lemmatize("going",pos='v')

words=["eating","eats","eaten","writing","writes","programming","programs","history","finally","finalized"]
for word in words:
    print(word+"---->"+lemmatizer.lemmatize(word,pos='v'))

lemmatizer.lemmatize("goes",pos='v')

lemmatizer.lemmatize("fairly",pos='v'),lemmatizer.lemmatize("sportingly")

 
 
 

