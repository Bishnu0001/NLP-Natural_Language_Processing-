sentence='''The Eiffel Tower is a
           lattice tower on the Champ de Mars in Paris, France. It is named after the engineer Gustave Eiffel
           , whose company designed and built the tower from 1887 to 1889
           '''  
           
import nltk
words=nltk.word_tokenize(sentence)
tagged=nltk.pos_tag(words)
print(tagged)

nltk.ne_chunk(tagged).draw() 



