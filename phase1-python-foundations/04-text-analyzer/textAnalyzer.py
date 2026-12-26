
# 04 TEXT ANALYZER

def countWords(prgph):
    wordsCounts = len(prgph.split())
    return wordsCounts 
    

def commonWord(prgh):
    words = prgh.lower().split()
    count = {}
    
    for word in words:
        if word in words:
            count[word] =+1
        else:
            count = 1
    return word

def longestWord(prgh):
    words = prgh.split()
    longWord = max(words, key=len)
    return longWord 

def main(paragraph):
    print('----- TEXT ANALYZER -------')
    print(' 📗 Paragraph:')
    for para in paragraph:
        print(para, end='')
    print()
    print('\n------Analyzed--------')  
    print(f'\nWords count: {countWords(paragraph)}')
    print(f'Most Common Word: {commonWord(Paragraph)}')
    print(f'Longest word: {longestWord(paragraph)}')
    
Paragraph = 'Hello my name is jeprey '
main(Paragraph)


    