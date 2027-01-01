# 设计参考记录

2026-11-30 检查了以下公开仓库文档与部分指令。本 skill 为定制撰写，未复制其代码、模板或指令文本，未捆绑第三方素材。

- https://github.com/feichanggege/ecommerce-visual-copywriting-skill ：参考证据与逐图策划思路；MIT。
- https://github.com/buluslan/gpt-image2-ecommerce ：参考场景与套图一致性思路；MIT。其直播模板偏截图，不用于本 skill 背景与贴片流程。
- https://github.com/xianyu110/ecommerce-image-skills ：参考任务分类与技术检查思路；MIT。
- https://github.com/BENZEMA216/ai-ecommerce-agent-skills ：检查到 CC-BY-NC-4.0，未复用到商业工作流。

后续若复制或实质改编上游内容，先核对当时具体文件许可，在交付包保留相应版权与许可文本。仓库自述质量不等于本地成图验证。模型、供应商与平台配置以当前可用能力和官方资料为准，不照搬推广链接。


## 2026-12-01 设计方法整合

经用户授权，将以下来源的设计方法重写并接入方案、样稿和交付流程。新增 `design-direction.md` 与 `visual-review.md`，并调整入口、交付模板与制作说明。未安装上游插件，未复制其脚本、主题、字体、图库或整段指令；新增方法文件包含适配改编，署名与许可保留于 [upstream-notices.md](upstream-notices.md)。原有产品保真、证据约束、制作路线继承与两次确认继续有效。

| 来源与核对文件 | 采用与适配 | 不直接迁入 |
|---|---|---|
| [Anthropic canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design)：SKILL.md、LICENSE.txt（Apache-2.0） | 先明确视觉方向，再以空间、色彩、材质和尺度落实；复查时精修已有元素 | 固定艺术宣言、极少文字/细字倾向、抽象艺术优先、假定用户已追加反馈、固定文件格式 |
| [unslop](https://github.com/heydamir/unslop)：skills/unslop/SKILL.md、references/signs.md（Damir Sokolovsky，CC BY 4.0） | 从商品语境形成方向，诊断实际画面，按问题范围改稿，强调少数有效视觉重点 | UI九轮固定次序、网页字体数值、普遍禁用粗字/渐变、截图转网页、额外确认、固定复查上限 |
| [Hallmark](https://github.com/Nutlope/hallmark)：skills/hallmark/SKILL.md、references/gates.md、LICENSE（MIT） | 素材与观看任务先行；区分正确性问题、风格判断及细节优化；查看实际导出与手机效果 | 主题抽签、网页模块数量/字数/照片比例、CSS检测器、交互动效门槛、默认子代理复核 |

这次整合是电商适配，不声称完整实现三个上游技能，也不保证提升转化率。新增检查的有效性需通过后续真实商品样稿验证；结构校验不能证明审美质量。上游版本可能变化，本记录只对应上述日期查看的文件。


## 2026-12-02 执行流程优化

按用户授权新增新建、续做、局部改稿、仅策划和仅诊断分流；参考按阶段及段落读取，调研按缺口触发，沿用有效SKU素材和确认。入口精简，合并逐图任务表，将成图验收集中到visual-review.md，制作文件保留方法。项目状态收敛为四部分，交付简洁展示而批次保留可追溯资料。保留2026-12-01整合的商品语境设计、视觉规范、问题诊断与分级复查，以及产品保真、证据约束、路线继承和默认两次确认；用户明确调整节奏时遵从。未更换图像工具或改动生成/合成脚本。
