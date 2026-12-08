import pyopenjtalk

# カタカナ→ひらがな
def to_hiragana(text):
    result = pyopenjtalk.g2p(text, kana=True)
    katakana = "ァアィイゥウェエォオカガキギクグケゲコゴサザシジスズセゼソゾタダチヂッツヅテデトド"
    katakana += "ナニヌネノハバパヒビピフブプヘベペホボポマミムメモャヤュユョヨラリルレロヮワヰヱヲンヴヵヶ"

    hiragana = "ぁあぃいぅうぇえぉおかがきぎくぐけげこごさざしじすずせぜそぞただちぢっつづてでとど"
    hiragana += "なにぬねのはばぱひびぴふぶぷへべぺほぼぽまみむめもゃやゅゆょよらりるれろゎわゐゑをんゔヵヶ"
    
    table = str.maketrans(katakana, hiragana)

    return result.translate(table)


# ひらがな→最終的に送る辞書
def to_dict(text):
    a_moji = "あかさたなはまやらわがざだばぱゃぁ"
    i_moji = "いきしちにひみりぎじぢびぴぃ"
    u_moji = "うくすつぬふむゆるぐずづぶぷぅゅ"
    e_moji = "えけせてねへめれげぜでべぺぇ"
    o_moji = "おこそとのほもよろをごぞどぼぽぉょ"
    n_moji = "ん"
    prev_moji = " "

    read_list = []
    prefix_list = []
    length_list = []
    pitch_list = []

    v_count = 0
    first_flag = True
    for char in text:
        # 最初の一回は空白にしよう
        if first_flag:
            read_list.append("-")
            prefix_list.append("-")
            length_list.append(1)
            pitch_list.append(1)
            v_count += 1
            first_flag = False
        # 伸ばし棒だったら2個分なので変更
        if char =="ー":
            length_list[-1] += 1
            continue
        # 小さい文字だったら前のやつに付ける
        elif char in "ゃゅょぁぃぅぇぉ":
            read_list[-1] += char
            prev_moji = char
            continue

        # これはどうしようかな
        elif char == "っ":
            read_list.append(" ")
            prefix_list.append(" ")
            length_list.append(1)
            prev_moji = " "
            v_count+=1
            continue
            
        # 普通のやつだったら追加
        read_list.append(char)
        length_list.append(1)

        if prev_moji in a_moji:
            prefix = "a"
        elif prev_moji in i_moji:
            prefix = "i"
        elif prev_moji in u_moji:
            prefix = "u"
        elif prev_moji in e_moji:
            prefix = "e"
        elif prev_moji in o_moji:
            prefix = "o"
        elif prev_moji in n_moji:
            prefix = "n"
        else:
            prefix = "-"
        prefix_list.append(prefix)
        prev_moji = char
        v_count += 1
        
        
    return {
        "v_count": v_count,
        "word": text,
        "read": read_list,
        "prefix": prefix_list,
        "length": length_list,
        "pitch": pitch_list
    }

print(to_dict("よっしゃーあ"))
#print(to_hiragana(result))