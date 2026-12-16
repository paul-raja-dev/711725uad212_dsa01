def is_anagram(s, t):
    count = {}
    for ch in s:
      count[ch] = count.get(ch, 0) + 1
    for ch in t:
      count[ch] = count.get(ch, 0) - 1
      
    for key in count:
      if count[key] != 0:
        return False
    return True
      


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
