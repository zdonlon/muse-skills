# 配音流程包 · 快速上手（给朋友）

千树让我把配音这套流程打包给你，你在那边也能自己配音。照下面 5 步走就行，
有问题直接找千树，或者发邮件给我这边。

## 1. 注册小米 MiMo，拿 Key（2 分钟）

打开 https://platform.xiaomimimo.com 注册账号，在后台找到 API Key。
TTS 模型现在是限时免费，用之前先看一眼价格页确认。

**Key 只存在你自己电脑上，不要写进任何文件、不要发给别人。**

## 2. 装环境（一次就行）

- Python 3.10 以上：https://www.python.org/downloads/（安装时勾选 Add Python to PATH）
- ffmpeg：https://ffmpeg.org/download.html，解压后把 bin 目录加进 PATH，
  命令行输入 `ffmpeg -version` 能出版本号就算装好了
- 装依赖：

```bash
pip install numpy
pip install praat-parselmouth   # 声调检查用，可选
pip install edge-tts            # 免费备选，可选
```

## 3. 把 Key 设成环境变量

Windows 命令行（每次新开窗口都要设一次，或者在系统设置里永久加）：

```cmd
set MIMO_API_KEY=你的Key
```

PowerShell：

```powershell
$env:MIMO_API_KEY='你的Key'
```

设完先试一句，确认通了再批量跑：

```bash
python scripts/mimo.py --model mimo-v2.5-tts --voice 白桦 ^
  --instructions "语速温和自然，句间稍作停顿，贴耳讲故事，不要赶" ^
  --text "1987年，纺织厂有个女工，叫小梅。" --format mp3 --output test.mp3
```

（`^` 是 Windows 命令行的换行符，PowerShell 里用反引号 `` ` ``，嫌麻烦就写成一行。）
能生成 test.mp3 并且有声音，就通了。

## 4. 按你的分镜稿跑全套

```bash
# ① 把每镜口播写进 texts.json（格式见 example/texts.json）
# ② 批量配音（男声旁白用 白桦，女角色对白用 茉莉）
python scripts/dub.py --texts texts.json --out 配音 --voice 白桦 --mimo scripts/mimo.py

# ③ 自审：看基频、响度、有没有段内空洞
python scripts/audit.py --dir 配音

# ④ 声调检查：多音字（更夫 gēng、夫妻 qī 等）逐个核对
python scripts/check_tone.py --file 配音/shot13.mp3 --start 5.5 --end 6.1

# ⑤ 写 splits.json（每屏一行，不超过 12 个字），生成字幕
python scripts/make_srt.py --texts texts.json --splits splits.json --durations 配音/durations.json --out-dir 配音
```

`example/` 里有 2 镜的完整示例，先拿它跑一遍 `make_srt.py` 熟悉流程。

## 5. 剪辑时注意

配音总时长和分镜稿估算时长一般对不上（估算每镜向上取整，36 镜能多出约 30 秒），
**不要改语速凑数**。剪辑按 `配音/durations.json` 里每段的实际时长、语音结束时间紧切，
不能直接把配音叠到按估算时长切好的片子上，不然越往后越错位。

详细规则、音色表、API 说明都在 `SKILL.md` 里；`乡土温情听书稿-剪辑配音规范.md`
是制作和验收的最高规则，配音那几条务必遵守（固定音色整段跑、不用 voicedesign 跑全片）。

## 音色速查

- 旁白（中年男声）：**白桦**（114 Hz，温和低沉，首选）
- 女角色对白：**茉莉**（225 Hz）或 **冰糖**（250 Hz）
- 免费备选 Edge TTS：`edge-tts --voice zh-CN-XiaoxiaoNeural --text "…" --file out.mp3`，
  完全免费不用 Key，中文 14 个音色；有的网络连不上，能连上再用。
