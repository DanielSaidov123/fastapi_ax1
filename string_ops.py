def reverse_str(s: str) -> str:
    return{"orjinal":s,"revers":s[::-1]}
      

def to_upper(s: str) -> str:
    return { "original": s, "uppercased":s.upper() }


def remove_vowels(s: str):
    arr=["a", "e", "i", "o", "u"]
    chr_s=""
    for i in s:
        if i in arr:
            continue
        chr_s+=i
    return { "original": s, "without_vowels": chr_s}

def remove_every_third(s: str) -> tuple[str, list[int], list[str]]:
    new_text=""
    for ch in range(len(s)):
        if ch%3==0:
            continue
        new_text+=s[ch]
    return { "original": s,"result": new_text}


def letter_counts_map(s: str) -> dict[str, int]:
    d={}
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    return {"original": "Mississippi","counts": d}

