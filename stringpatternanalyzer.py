
txt = input("Enter text: ")
print(f"Total characters (with spaces): {len(txt.strip())}")
txt_without_spaces  = len(txt.replace(" ","").strip())
print(f"Total characters (without spaces) : {txt_without_spaces}")
words = txt.split()
print(f"Total words: {len(words)}")
d = {}
for i in txt : 
    if i.lower() in d :
        d[i] += 1
    else:
        d[i] = 1
high_value = 0
my_key = 0
# for value, key in d :
#     if value > high_value:
#         high_value = value
#         my_key = key

print(f"Character frequency : {d}")
