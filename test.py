from generate_readlist import to_dict, to_hiragana
from generateUSTX import create_ustx


text = "シュークリーム美味しい"

hiragana = to_hiragana(text)

print(hiragana)
print()

dictionary = to_dict(hiragana)
print(dictionary)
print()


create_ustx(
    lyrics=dictionary,
    output_path="test.ustx",
    speed=480,
    tone=60,
    bpm=250,
)