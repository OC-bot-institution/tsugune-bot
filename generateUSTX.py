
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
    for i_moji, char in enumerate(lyrics):
        if char.isspace():
            continue

        a = "あかさたなはまやらわがざだばぱ"
        i_moji = "いきしちにひみりぎじぢびぴ"
        u = "うくすつぬふむゆるぐずづぶぷ"
        e = "えけせてねへめれげぜでべぺ"
        o = "おこそとのほもよろをごぞどぼぽ"

        moji = ""
        if char in a:
            moji = "a "+char
        elif char in i_moji:
            moji = "i "+char
        elif char in u:
            moji = "u "+char
        elif char in e:
            moji = "e "+char
        elif char in o:
            moji = "o "+char
        else:
            moji = char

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
        bpm=240,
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