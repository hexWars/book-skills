# Book Skills · 读书知识库

这里收录了 **23 本书**的读书 Skill。选一本，把它的文件夹导入 AI 助手，就可以按章节查概念、对照人物，或者用书里的方法分析一个具体问题。**无需准备电子书，也不用重新生成。**

比如，导入[《乡土中国》](./from-the-soil-study/SKILL.md)后，可以这样问：

> 用《乡土中国》里的“差序格局”解释一下，为什么同样是借钱，亲戚、同事和陌生人得到的回答可能完全不同？再举一个这个概念解释不了的例子。

## 这些 Skill 是怎么来的？

我最初是想让读过的书更方便查阅。比如记得一个概念，想把它用到眼前的问题上，却想不起该翻哪一章。把每本书整理成一个 Skill 后，AI 助手就能先看目录，再按问题找到相关笔记。

整理时用到了 [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill)。它能把书籍和文档整理成 AI 助手可以按需查阅的资料。每个文件夹里的 `SKILL.md` 是入口，其他文件保存章节笔记、概念或人物关系。不同书的组织方式略有不同。

同一本书，大家没必要各自再做一遍。所以我把整理好的读书 Skill 单独放在这里，通过 GitHub Actions 自动更新书目和内容。想自己制作新书的 Skill，可以从上面的原项目开始。

## 怎么导入？

**手动导入**　点击本页上方的 **Code → Download ZIP**，解压后，把想读的那本书的整个文件夹复制到 AI 助手的技能目录。重新打开会话，用书名提问即可。请保留同目录的笔记，只复制 `SKILL.md` 会缺少资料。

**使用 Skillshare**　如果已经配置好目标应用，运行以下命令即可安装《乡土中国》：

```sh
skillshare install hexWars/book-skills --skill from-the-soil-study -g
skillshare sync -g
```

想换一本，把 `from-the-soil-study` 换成对应的文件夹名。想安装全部，把 `--skill from-the-soil-study` 换成 `--all`。

## 书目

点击书名查看 `SKILL.md`。这些资料是 AI 辅助整理的读书笔记，可能有疏漏。需要准确引用时，请核对原著。

| 书名 | 作者 | 主题简介 |
| --- | --- | --- |
| [《为爱成婚》](./wach/SKILL.md) | 斯蒂芬妮·孔茨 | 婚姻制度与爱情观的变迁 |
| [《乡土中国》](./from-the-soil-study/SKILL.md) | 费孝通 | 差序格局、礼治与熟人社会 |
| [《人工智能之不能》](./limits-of-ai-study/SKILL.md) | 马兆远 | 数学、物理与人工智能的能力边界 |
| [《人生的智慧》](./renshengdezhihui/SKILL.md) | 叔本华 | 幸福与人的性格、财产和名望 |
| [《人类简史》](./renleijianshi/SKILL.md) | 尤瓦尔·赫拉利 | 认知、农业与科学革命 |
| [《全球通史》](./quanqiutongshi/SKILL.md) | 斯塔夫里阿诺斯 | 从史前社会到全球联系的形成 |
| [《好好学习》](./haohaoxuexi/SKILL.md) | 成甲 | 临界知识与个人学习方法 |
| [《小镇奇谈》](./xzqt/SKILL.md) | 索何夫 | 三线小镇中的科幻设定与人物关系 |
| [《工作、消费主义和新穷人》](./gongzuoxfzyhxqr/SKILL.md) | 齐格蒙特·鲍曼 | 消费社会如何重新定义贫困 |
| [《幸福之路》](./conquest-of-happiness-study/SKILL.md) | 伯特兰·罗素 | 如何从竞争、嫉妒和疲劳中走出来 |
| [《才华贵族》](./chgz/SKILL.md) | 阿德里安·伍尔德里奇 | 优绩制的兴起与社会分化 |
| [《智人之上》](./zhirenzhishang/SKILL.md) | 尤瓦尔·赫拉利 | 信息网络、权力与人工智能 |
| [《智造中国》](./intelligent-manufacturing-china-study/SKILL.md) | 马兆远 | 制造业升级、工程教育与技术转移 |
| [《枪炮、病菌与钢铁》](./qiangpaobingjunyugangtie/SKILL.md) | 贾雷德·戴蒙德 | 地理环境如何影响文明发展 |
| [《沧浪之水》](./canglang-water-study/SKILL.md) | 阎真 | 池大为的仕途与道德选择 |
| [《精英的傲慢》](./jydam/SKILL.md) | 迈克尔·桑德尔 | 成功、运气与劳动尊严 |
| [《纳瓦尔宝典》](./nawaerbaodian/SKILL.md) | 埃里克·乔根森 | 专长、杠杆与幸福 |
| [《置身事内》](./zhishenshinei/SKILL.md) | 兰小欢 | 地方政府、土地财政与中国经济 |
| [《西方哲学史》](./xfzxs/SKILL.md) | 斯通普夫、菲泽 | 西方哲学流派和核心问题 |
| [《认知天性》](./renzhitianxing/SKILL.md) | 布朗、罗迪格、麦克丹尼尔 | 检索练习、间隔学习与记忆 |
| [《认知觉醒》](./rzjx/SKILL.md) | 周岭 | 注意力、自我觉察与习惯 |
| [《霍乱时期的爱情》](./love-in-the-time-of-cholera-study/SKILL.md) | 加西亚·马尔克斯 | 爱情、婚姻与衰老的叙事 |
| [《黄仁勋：英伟达之芯》](./jensen-huang-nvidia-study/SKILL.md) | 斯蒂芬·威特 | 英伟达从图形芯片走向人工智能的关键决策 |
