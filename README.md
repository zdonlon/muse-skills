# Muse Skills 合集

我日常在用的 AI Agent 技能（Skills）合集：每个技能一个文件夹，`SKILL.md` 是给 Agent 看的操作手册，`skill.yaml` 是检索元数据。内容来自实际项目中反复踩坑后沉淀的方法，不是演示稿。

## 技能列表

| 技能 | 用途 |
| --- | --- |
| [defect-audit](defect-audit/) | 代码挖 Bug 审查：发现 → 准备 → 修复 → 最终校验四段流程，系统化挖既有代码的潜在缺陷 |
| [dubbing-workflow](dubbing-workflow/) | 配音工作流：口播按镜切分、固定音色批量合成（小米 MiMo TTS）、逐段自审、生成字幕、交付配音包，含可运行脚本与示例 |
| [equationnews](equationnews/) | 方程式新闻（EquationNews）公开加密快讯 API 的查询方法，无需 Key |
| [in_scene_text_pasting](in_scene_text_pasting/) | 画面内文字贴字法：招牌、匾额、书信等文字不让生图模型画，留空后用真字体按实测四角透视贴合 |
| [multi_view_scene_consistency](multi_view_scene_consistency/) | 多视角场景一致性：先出全景格局图当参考，再按机位出图并逐项对位，避免空间方位漂移 |
| [blocked_video_generation_fallback](blocked_video_generation_fallback/) | 视频生成被地区拦截时的兜底：一次失败即停、单探针验证解锁、转代码渲染方案 |
| [evidence_first_claims](evidence_first_claims/) | 先查一手证据再下结论：视频内容、能力渠道、作者归属等断言先核实，并保存生成提示词备查 |

## 说明

- 每个技能自带说明，拿去改路径和参数即可用在自己的 Agent 工作流里。
- `dubbing-workflow` 的脚本从环境变量 `MIMO_API_KEY` 读密钥，仓库内不含任何真实密钥。
- `defect-audit` 蒸馏自 [Chisiki1/muse-agent-operations-kit](https://github.com/Chisiki1/muse-agent-operations-kit) 的两份英文文档（MIT 协议），原文在该技能的 `references/` 下，归属说明见 [defect-audit/LICENSE-third-party.md](defect-audit/LICENSE-third-party.md)。
