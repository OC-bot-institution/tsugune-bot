
from ruamel.yaml import YAML
from pathlib import Path
import subprocess

def create_ustx(
    lyrics: dict,
    output_path: str = "output.ustx",
    speed: int=480,
    tone: int = 60,
    bpm: int = 120,
    singer: str = "償音ハム",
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
    position = 0
    for i in range(lyrics["v_count"]):
        duration = speed*lyrics["length"][i]
        if lyrics["read"][i] == "-":
            lyric = "R"
        else:
            lyric = lyrics["prefix"][i] + " " + lyrics["read"][i]
        note = {
            "position": position,
            "duration": duration,
            "tone": tone,
            "lyric": lyric,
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
        position += duration

    # パート全体の長さ
    project["voice_parts"][0]["duration"] = position

    # YAML出力
    with open(output_path, "w", encoding="utf-8") as f:
        yaml.dump(project, f)

    print(f"USTX generated: {output_path}")


def synthesize(lyrics, output="output.wav", tone=72):
    ustx_path = Path("temp.ustx")

    create_ustx(
        lyrics=lyrics,
        output_path=str(ustx_path),
        tone=tone,
        speed=480,
        bpm=380,
    )

    subprocess.run(
        [
            "ou-render.exe",
            str(ustx_path.resolve()),
            str(Path(output).resolve()),
        ],
        check=True,
    )