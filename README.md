# Dance

[去 Vibe Motion 主页](https://github.com/vibe-motion) 看我平时怎么用 AI 做视频，找动效参考、音效工具和实操教程。

给一段音乐，让代码跟着跳舞。**Dance** 是一个给编程智能体用的 Skill。它会先听音乐里的重拍、切分和停顿，再用代码编排 2D 动画、3D 场景、粒子和运镜，最后渲染成带声音的 MP4。

## 复制这句话试试

把音乐文件和下面这句话一起发给能读取 GitHub 仓库、运行代码和渲染视频的智能体。

> 读取 https://github.com/vibe-motion/dance 里的 SKILL.md，用我上传的音乐做一支 3:4 竖屏短片。让镜头、粒子和角色跟着音乐跳舞。输出带声音的 MP4，保留可编辑的源码。

想先试一小段，可以把「用我上传的音乐」换成「用仓库自带音乐的前 8 秒」。已经安装这个 Skill 的话，也可以直接用 `$dance` 开头。

## 让转场接得上

可以只描述希望观众跟着看的东西，把具体实现交给智能体。比如想让观众一直跟着一个圆环走，可以这样写。

> 第一次绕到背面，完整看见发光的 ∞。第二次拉开时，两个环才变成 3D。让镜头从 D 中间穿过去，远处的太阳从洞里露出来。猫在太阳前开始跳舞，舞台上不再留字。

改片时，告诉它**哪一拍要变、哪些东西要保留**，更容易得到想要的结果。

> 猫第一次耸肩前 125 毫秒，先听到一声短促的人声。让最响的部分落在肩膀发力时。画面、鼓点和后面的猫叫都别动。

## 音乐和画幅

- 上传自己的音乐，或指定音频文件和起止时间。默认保留音乐原速。
- 选择默认音乐时，使用 DR MØB 与 Chris Linton 的 [Fearless Funk (Slowed) 片段](assets/fearless-funk-slowed.mp3)，时长 41.70 秒。也可以明确要求做无声版。
- 默认竖屏为 1080 × 1440，快速动作优先用 60 fps。需要横屏、其他帧率或更短的成片，可以直接写进提示词。

## 想自己调节奏

[完整工作流](SKILL.md) · [分镜与运镜](references/direction.md) · [动效与转场](references/effects.md) · [手机建模参考](references/iphone.md)

下面的辅助脚本用于分析音乐和检查成片。运行它们需要 Python 3、FFmpeg、NumPy 和 Pillow。实际绘制和渲染由智能体按分镜选用 Blender、Three.js 或其他工具完成。

在仓库根目录运行这几行，可以找出默认音乐前 8 秒里适合落动作的位置。

```sh
mkdir -p work
BGM="$(python3 scripts/default_bgm.py "$PWD/work")"
python3 scripts/cues.py "$BGM" --duration 8 --fps 60 -o work/cues.json
```

打开 `work/cues.json`，每个 `events` 条目都标有时间、帧号、相对强度和频段。比如默认片段的 0.125 秒处有一个高频重音，可以让一道反光在第 8 帧掠过镜头。挑几个重音安排动作，给起跳前的蓄力和落地后的回弹留出时间。

有了成片，还可以把关键帧排在一起，检查镜头切换时主体的位置和运动方向。示例假设视频保存在 `work/Dance.mp4`，帧号从 0 开始。

```sh
# 按时间顺序查看四个画面
python3 scripts/seams.py work/Dance.mp4 0 120 240 360 --board -o work/board.png

# 对照切点前一帧、两帧叠图和新镜头首帧
python3 scripts/seams.py work/Dance.mp4 120 240 -o work/seams.png
```
