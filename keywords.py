import keyword
print("keywords list")
print(keyword.kwlist)

print("keyword length")
print(len(keyword.kwlist))

word="while"
if word in keyword.kwlist:
    print("available")
else:
    print("not available")