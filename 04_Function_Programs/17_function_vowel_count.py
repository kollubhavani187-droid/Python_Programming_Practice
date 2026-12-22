def count_vowels(text):
    count=0
    for ch in text:
     if ch in "aeiou":
        count+=1
    return count
word=input("Enter a word:")
result=count_vowels(word)
print("Number of vowels:",result)
        
