
from ruamel.yaml import YAML
from pathlib import Path
import copy
import subprocess

def create_ustx(
    lyrics: str,
    output_path: str = "output.ustx",
    note_length: int = 480,
    tone: int = 60,
    bpm: int = 120,
    singer: str = "宵雨らいな",
):
    yaml = YAML()
    yaml.preserve_quotes = True

    # USTXの基本構造
    project = {
        "name": "Generated Project",
        "comment": "",
        "output_dir": "Vocal",
        "cache_dir": "UCache",
        "ustx_version": "0.7",
        "resolution": 480,
        "bpm": bpm,
        "beat_per_bar": 4,
        "beat_unit": 4,
        "expressions": {},
        "exp_selectors": [],
        "exp_primary": 0,
        "exp_secondary": 1,
        "key": 0,
        "time_signatures": [
            {
                "bar_position": 0,
                "beat_per_bar": 4,
                "beat_unit": 4,
            }
        ],
        "tempos": [
            {
                "position": 0,
                "bpm": bpm,
            }
        ],
        "tracks": [
            {
                "singer": singer,
                "phonemizer":
                    "OpenUtau.Plugin.Builtin.JapanesePresampPhonemizer",
                "renderer_settings": {
                    "renderer": "WORLDLINE-R"
                },
                "track_name": "Track1",
                "track_color": "Blue",
                "mute": False,
                "solo": False,
                "volume": 0,
                "pan": 0,
                "track_expressions": [],
                "voice_color_names": [""],
            }
        ],
        "voice_parts": [
            {
                "duration": 0,
                "name": "Generated Part",
                "comment": "",
                "track_no": 0,
                "position": 0,
                "notes": [],
                "curves": [],
            }
        ],
        "wave_parts": [],
    }

    # 音符の初期設定
    prev_moji = ""
    for i_moji, char in enumerate(lyrics):
        if char.isspace():
            continue

        a_moji = "あかさたなはまやらわがざだばぱ"
        i_moji = "いきしちにひみりぎじぢびぴ"
        u_moji = "うくすつぬふむゆるぐずづぶぷ"
        e_moji = "えけせてねへめれげぜでべぺ"
        o_moji = "おこそとのほもよろをごぞどぼぽ"
        n_moji = "ん"

        moji = ""
        if prev_moji in a_moji:
            moji = "a "+char
        elif prev_moji in i_moji:
            moji = "i "+char
        elif prev_moji in u_moji:
            moji = "u "+char
        elif prev_moji in e_moji:
            moji = "e "+char
        elif prev_moji in o_moji:
            moji = "o "+char
        elif prev_moji in n_moji:
            moji = "n "+char
        else:
            moji = "- "+char
        prev_moji = char

        note = {
            "position": len(project["voice_parts"][0]["notes"])
                        * note_length,
            "duration": note_length,
            "tone": tone,
            "lyric": moji,
            "pitch": {
                "data": [
                    {"x": -40, "y": 0, "shape": "io"},
                    {"x": 40, "y": 0, "shape": "io"},
                ],
                "snap_first": True,
            },
            "vibrato": {
                "length": 0,
                "period": 175,
                "depth": 25,
                "in": 10,
                "out": 10,
                "shift": 0,
                "drift": 0,
                "vol_link": 0,
            },
            "phoneme_expressions": [],
            "phoneme_overrides": [],
        }

        project["voice_parts"][0]["notes"].append(note)

    # パート全体の長さ
    project["voice_parts"][0]["duration"] = (
        len(project["voice_parts"][0]["notes"]) * note_length
    )

    # YAML出力
    with open(output_path, "w", encoding="utf-8") as f:
        yaml.dump(project, f)

    print(f"USTX generated: {output_path}")


def synthesize(lyrics, output="output.wav"):
    ustx_path = Path("temp.ustx")

    create_ustx(
        lyrics=lyrics,
        output_path=str(ustx_path),
        tone=60,
        note_length=480,
        bpm=250,
    )

    subprocess.run(
        [
            "ou-render.exe",
            str(ustx_path.resolve()),
            str(Path(output).resolve()),
        ],
        check=True,
    )



# synthesize("こんにちは")