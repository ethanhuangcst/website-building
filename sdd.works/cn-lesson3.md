[vc_row][vc_column][vc_column_text css="" el_id="page-top"]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works">返回首页</a></div>
[/vc_column_text][vc_column_text css="" el_id="tools-prep-top"]
<div class="sdd-lesson">
<h1><span style="font-size: medium;">SDD Overview</span></h1>
<p style="font-size: 12pt;"></p>

</div>
[/vc_column_text][vc_column_text css=""]
<h4 style="font-size: 14pt;"><strong>Step 1 - 根据实战产品分组</strong></h4>
<ul>
 	<li style="font-size: 12pt;"><strong> 和你的伙伴们商定要做什么产品 </strong></li>
 	<li style="font-size: 12pt;"><strong> 下面的点子仅供你参考 </strong></li>
 	<li style="font-size: 12pt;"><strong> 根据产品分组，3-4人一组为佳 </strong></li>
</ul>
[/vc_column_text][vc_tta_tabs title_tag="h4" active_section="1" el_id="tools-prep" el_class="sdd-lesson-tabs"][vc_tta_section title="PokeTrade" tab_id="1783170715372-f8ee5c6b-8348"][vc_column_text css=""]
<h4 style="font-size: 12pt;"><b>PokeTrade</b></h4>
[terminal markdown]
# PokeTrade — 业务需求

## 是什么

PokeTrade 是一款 AI 辅助的宝可梦卡（Pokémon TCG）收藏与交换助手。它帮助收藏者查卡、管理已有与想要清单、对比市场价格，并判断一笔交换或购买是否合理。它结合大语言模型（LLM）、智能体（agent）、MCP 服务与图鉴/价格数据（如 TCGdex）。它不执行交易、不处理支付，也不替代宝可梦公司（Pokémon Company）官方规则、店铺政策或交易平台条款。

## 给谁用

主要面向需要在买、卖、换之前弄清卡牌身份与价格背景的宝可梦 TCG 收藏者与轻度交换者。帮孩子管理收藏的家长，以及常去本地卡店的玩家也可使用。

## 如何拼在一起

- **Web 应用** — 账户、收藏、想要清单、卡牌卡片、交换草稿本与分析视图。浏览器只与应用后端通信。
- **poke-catalog-mcp** — 搜索卡牌，并从已批准的图鉴提供方（主选：TCGdex）获取系列、稀有度、图片与市场价格快照。
- **poke-trade-agent** — 使用 MCP 数据与 RAG 知识分析价值与交换公允性；区分图鉴事实、评估与价格预测。
- **poke-rules-rag** — 为智能体提供系列发售、赛制合法性说明、评级基础与常见交换坑点。

## 功能

### 用户账户

- 注册新用户（姓名、邮箱、可选头像、收藏经验等级、密码）
- 使用邮箱与密码登录
- 通过邮箱重置密码
- 已登录页面右上角页头：“Hello, [Username]” + 头像 + Logout

### 收藏卡片

- 以响应式网格展示已拥有卡牌，可按系列、稀有度、语言筛选
- 每张卡显示名称、系列、编号、品相（用户填写）、数量、最新价格快照、缩略图（用户照片或图鉴图），数据缺失时有明确占位
- 点击卡牌打开卡牌详情；点击系列打开系列总览

### 想要清单

- 添加用户想找的卡；显示想要数量与可选最高可接受价格
- 当想要清单中的卡出现在其他用户的公开交换报价中时高亮（若后续启用分享）
- 同一卡牌身份禁止重复想要条目，除非品相变体不同

### 添加 / 搜索卡牌

- 按卡名、系列代码或卡号搜索（经 poke-catalog-mcp）
- 出现多个匹配时选择正确印刷版本（语言、系列、变体）
- 加入收藏或想要清单；记录品相与数量
- 添加或编辑已拥有卡时，可手动上传卡牌照片（相机或文件）；照片与该收藏条目一并存储
- 有用户照片时优先作缩略图；否则用图鉴图；两者皆无则显示占位
- 校验文件类型与大小；允许在确认后替换或删除已上传照片

### 卡牌详情

- 弹窗或页面展示完整图鉴信息、图片（用户照片和/或图鉴图）与价格历史摘要；可通过关闭、Escape 或点击外部关闭
- 可在详情中上传、替换或删除卡牌照片
- 链接到交换分析；显示价格来源与最近更新时间
- 从收藏 / 想要清单移除时需确认

### 价格状态分级

- 价格信号：绿（稳定 / 接近近期均价）、黄（波动大或不完整）、红（异常 / 不可靠 / 来源冲突）— 须有文字标签与说明
- 交换公允性：绿（均衡）、黄（有偏）、红（明显一边倒）— 须有文字标签与说明
- 仅靠颜色不够

### 图鉴 / 价格 MCP — poke-catalog-mcp

- 内置 MCP：搜索卡牌并获取图鉴元数据与市场价格（在可用时含 TCGPlayer 美元、Cardmarket 欧元）
- 规范化提供方数据；标记过期、缺失或冲突的价格
- 返回标准化卡牌身份、价格快照、来源、最近更新与置信度

### 收藏提醒

- 在收藏卡片与卡牌详情上显示价格变动与数据质量警告
- 覆盖大幅波动、缺价、系列再版，以及品相相关注意事项
- 当已追踪卡牌的价格信号变得更严重时明确高亮

### 交换草稿本

- 选择给出的卡与想要的卡；显示双方合计与差额
- 支持多卡组合包；每行显示货币与来源
- 保存草稿；清空需确认

### 交换分析智能体 — poke-trade-agent

- 使用 poke-catalog-mcp 与 poke-rules-rag 分析拟议交换
- 考虑印刷稀有度、品相假设、语言、近期均价（可用时 avg1/7/30）与数据缺口
- 区分图鉴事实、评估与预测；不得将市场估值表述为保证成交价

### 交换分析

- 针对所选交换草稿的页面：双方价值、差额、波动说明、对收藏者的影响、来源、最近更新与置信度
- 可就所选交换对话（交换草稿保持在会话上下文中）
- 智能体提示词存放在独立、纳入版本控制的文件中

### 系列总览

- 针对所选系列的页面：身份、卡数、已有 vs 缺失、价格覆盖、来源、最近更新与置信度
- 可就所选系列对话（系列保持在会话上下文中）
- 智能体提示词存放在独立、纳入版本控制的文件中

### 规则 / 市场 RAG — poke-rules-rag

- 知识库：常见 TCG 交换实践、评级基础、再版意识与交易平台注意事项
- 应用启动时加载通用知识；访问新系列时按需加载系列说明
- 优先权威或来源可靠的资料；条目在可用时应含来源与日期

### 数据质量

- 始终显示价格与图鉴信息的最近更新时间
- 标记过期、不完整、不可用或冲突的数据；区分标价、最近成交与均价
- AI 价值判断不得表述为宝可梦公司、店铺或交易平台的官方估值
- 单一提供方故障不得拖垮整个应用

### 性能

- 价格更新加载时立即展示已存储的收藏信息
- 满足仪表盘、搜索、详情、系列总览与 AI 响应的时延目标
- 缓存须带最近更新时间；不得将缓存价格标为实时行情
- 使用超时、重试与回退；避免不必要的重复 API/MCP/RAG/LLM 调用

## 成功定义

收藏者能在一处管理收藏与想要清单，快速看出哪些卡或交换需要关注，理解主要价格理由及其来源与置信度，用自然语言追问，并为更公允的交换做好准备——同时仍以店铺、交易平台与当面验卡为最终依据。

[/terminal][/vc_column_text][/vc_tta_section][vc_tta_section title="What2Eat" tab_id="1778205591113-0e89b903-497d"][vc_column_text css=""]
<h4 style="font-size: 12pt;"><b>吃点啥</b></h4>
[terminal markdown]
# What2Eat — 业务需求

## 是什么

What2Eat 是一款面向「不知道吃什么」场景的 AI 辅助用餐决策助手。它根据偏好、约束、位置、天气与时段，帮助用户选出一道菜或附近一家店。它结合大语言模型（LLM）、智能体（agent）、MCP 服务、地图/地点数据，以及可选的点评 enrichment。它不代下单、不处理支付，也不替代餐厅菜单、过敏原标注或医学饮食建议。

## 给谁用

主要面向希望快速、带约束得到推荐的个人与小团体（「今晚吃什么？」）。公司午餐群、新城市旅客，以及饮食偏好不一致的家庭也可使用。

## 如何拼在一起

- **Web 应用** — 账户、偏好档案、「现在就定」流程、已存地点与解释视图。浏览器只与应用后端通信。
- **eat-places-mcp** — 对用户区域做地理编码，并从已批准的地图与地点提供方（Google Maps / 高德 AMap / Maps MCP；可选 Tripadvisor Terra enrichment）获取附近餐厅/兴趣点、营业时间与基础地点信息。
- **what2eat-agent** — 使用 MCP 数据与 RAG 知识对选项排序；区分地点事实、评估与建议。
- **food-pref-rag** — 为智能体提供菜系模式、常见饮食约束与用餐时段启发式。

## 功能

### 用户账户

- 注册新用户（姓名、邮箱、可选头像、默认城市/区域、密码）
- 使用邮箱与密码登录
- 通过邮箱重置密码
- 已登录页面右上角页头：“Hello, [Username]” + 头像 + Logout

### 偏好档案

- 采集喜欢/不喜欢的菜系、辣度耐受、预算档、默认用餐人数，以及硬约束（如素食、不吃猪肉；坚果过敏等仅作为用户自述标记）
- 保存用餐情境：工作日午餐、周末晚餐、速食、庆祝
- 可随时编辑偏好；档案上显示最近更新时间

### 现在就定

- 从当前位置（或钉选区域）+ 用餐情境 + 可选「我想吃…」文本开始
- 在营业时间可用时应用时段与「现在营业」过滤
- 返回短列表排序结果（非无限信息流）；允许在相同约束下重新洗牌
- 空结果须给出明确原因（过滤过严、附近无店、提供方故障）

### 选项卡片

- 以响应式列表或网格展示推荐地点/菜品
- 每张卡显示名称、菜系标签、可用时的距离/预计到达、价格档、营业状态、匹配理由，数据缺失时有明确占位
- 点击卡片打开地点详情；点击地图钉打开地图聚焦

### 地点详情

- 弹窗或页面展示地址、营业时间、可用时的联系方式、点评摘要（若已配置 enrichment）与匹配解释；可通过关闭、Escape 或点击外部关闭
- 链接到「为什么选这个」分析；显示来源与最近更新
- 收藏或忽略需确认

### 匹配分级

- 契合度：绿（强匹配）、黄（部分匹配 / 有取舍）、红（弱匹配 / 与硬约束冲突）— 须有文字标签与说明
- 可达就绪：绿（很可能营业 / 可达）、黄（营业时间或距离不确定）、红（已关 / 不可达 / 数据缺失）— 须有文字标签与说明
- 仅靠颜色不够

### 地点 MCP — eat-places-mcp

- 内置 MCP：解析位置并获取附近用餐选项与地点详情
- 规范化提供方数据；标记过期、缺失或冲突的营业时间与评分
- 返回标准化地点身份、距离、已知时的营业状态、来源、最近更新与置信度

### 决策提醒

- 在选项卡片与地点详情上显示警告
- 覆盖现在已关、路程过长、营业时间不完整、过敏原不确定，以及冲突的点评信号
- 刷新后若首选变弱，须明确高亮

### 收藏与历史

- 保存喜欢的地点；对反复忽略的地点设置冷静期隐藏
- 展示近期决策：选了什么，以及用户是否标记「去了 / 跳过」
- 允许用更新后的实时地点状态重跑过去的一次决策

### 决策分析智能体 — what2eat-agent

- 使用 eat-places-mcp 与 food-pref-rag 分析候选
- 考虑偏好、约束、距离、营业状态、天气（若可用）、人数与预算
- 区分已确认的地点事实、评估与建议；不得将猜测表述为菜单或过敏原事实

### 为什么选这个

- 针对所选选项的页面：匹配理由、取舍、备选、来源、最近更新与置信度
- 可就所选地点或「附近还有什么？」对话（选择保持在会话上下文中）
- 智能体提示词存放在独立、纳入版本控制的文件中

### 群组模式

- 在同一会话中收集多名参与者的简短偏好投票
- 合并硬约束（排除项取并集）；按共同喜好排序
- 群体无法收敛时显示分歧说明

### 饮食偏好 RAG — food-pref-rag

- 知识库：菜系搭配、用餐时段启发式与常见饮食约束模式
- 应用启动时加载通用知识；进入新城市或新菜系族时按需加载本地/菜系说明
- 优先来源可靠的资料；条目在可用时应含来源与日期
- 不得将 RAG 内容当作医学或法律饮食建议

### 数据质量

- 始终显示地点与点评信息的最近更新时间
- 标记过期、不完整、不可用或冲突的数据；区分用户偏好、地点事实与模型建议
- AI 推荐不得表述为餐厅官方承诺或健康指导
- 单一提供方故障不得拖垮整个应用

### 性能

- 附近搜索加载时立即展示已知收藏
- 满足「现在就定」、搜索、详情与 AI 响应的时延目标
- 缓存须带最近更新时间；不得将缓存的营业/关门状态标为有保证的实时状态
- 使用超时、重试与回退；避免不必要的重复 API/MCP/RAG/LLM 调用

## 成功定义

用户能一次设好偏好，快速得到少量合适选项，理解每个选择为何合适（以及哪些不确定），用自然语言追问，并准备出发——同时在下单前仍核对餐厅自己的菜单、营业时间与过敏原信息。

[/terminal][/vc_column_text][/vc_tta_section][vc_tta_section title="Where2Play" tab_id="1784882163566-c214ad10-b875"][vc_column_text css=""]
<h4 style="font-size: 12pt;"><b>去哪玩</b></h4>
[terminal markdown]
# Where2Play — 业务需求

## 是什么

Where2Play 是一款 AI 辅助的活动与出游去处发现工具。它根据位置、天气、可用时间、年龄段与心情，帮助人们决定去哪里玩——公园、室内游乐、运动场、亲子景点与轻松聚会点。它结合大语言模型（LLM）、智能体（agent）、MCP 服务、地图/地点数据，以及可选的点评 enrichment。它不代订票、不处理支付，也不替代场馆规则、安全告示或官方营业时间。

## 给谁用

主要面向带着明确约束（孩子年龄、下雨、时间短）找「附近有什么好玩」的家庭、朋友与小团体。计划散步或轻度活动的个人也可使用。

## 如何拼在一起

- **Web 应用** — 账户、游玩档案、「找点什么」流程、已存地点、出游计划与解释视图。浏览器只与应用后端通信。
- **play-places-mcp** — 对用户区域做地理编码，并从已批准的地图与地点提供方（Google Maps / 高德 AMap / Maps MCP；可选 Tripadvisor Terra enrichment）获取附近场馆/兴趣点、营业时间与基础地点信息；相关时可附带当地天气。
- **where2play-agent** — 使用 MCP 数据与 RAG 知识对出游选项排序；区分地点事实、评估与建议。
- **play-context-rag** — 为智能体提供活动类型启发式、天气适宜性与年龄段说明。

## 功能

### 用户账户

- 注册新用户（姓名、邮箱、可选头像、默认城市/区域、密码）
- 使用邮箱与密码登录
- 通过邮箱重置密码
- 已登录页面右上角页头：“Hello, [Username]” + 头像 + Logout

### 游玩档案

- 采集偏好活动类型（公园、游乐场、博物馆、运动、室内软体乐园、风景散步）、精力水平、预算档，以及出行便利备注（用户自述的推车友好、无台阶等）
- 保存家庭成员年龄段（仅区间；不要求医疗数据）
- 可随时编辑档案；显示最近更新时间

### 找点什么

- 从当前位置（或钉选区域）+ 时间预算 + 天气感知开关 + 可选心情文本开始
- 在营业时间可用时应用「现在营业」/「还能开 N 分钟」过滤
- 返回地点或出游点子的短列表排序；允许在相同约束下重新洗牌
- 空结果须给出明确原因（过滤过严、纯户外遇恶劣天气、提供方故障）

### 地点卡片

- 以响应式网格或列表展示推荐地点，先按契合度再按距离排序
- 每张卡显示名称、活动标签、可用时的距离/预计到达、室内/室外、天气契合、营业状态，数据缺失时有明确占位
- 点击卡片打开地点详情；点击区域名打开区域快照

### 地点详情

- 弹窗或页面展示地址、营业时间、适宜年龄说明（启发式）、已配置 enrichment 时的点评摘要，以及匹配解释；可通过关闭、Escape 或点击外部关闭
- 链接到「为什么选这次出游」分析；显示来源与最近更新
- 收藏或忽略需确认

### 契合分级

- 出游契合：绿（强匹配）、黄（部分匹配 / 有取舍）、红（弱匹配 / 与硬约束冲突）— 须有文字标签与说明
- 条件状态：绿（天气与营业时间看起来合适）、黄（天气勉强或营业时间不确定）、红（已关 / 恶劣天气 / 不可达）— 须有文字标签与说明
- 仅靠颜色不够

### 地点 / 条件 MCP — play-places-mcp

- 内置 MCP：解析位置并获取附近与游玩相关的地点；有用时附带当地天气摘要
- 规范化提供方数据；标记过期、缺失或冲突的营业时间与评分
- 返回标准化地点身份、距离、已知时的室内/室外、来源、最近更新与置信度

### 出游提醒

- 在地点卡片与地点详情上显示警告
- 覆盖即将关门、户外选项的雨/热提示、营业时间不完整，以及路程相对时间预算过长
- 刷新后若首选变弱，须明确高亮

### 收藏与出游计划

- 保存喜欢的地点；可组成简单出游计划（有序停靠点 + 可选缓冲时间）
- 展示近期出游及「去了 / 跳过」反馈
- 允许用更新后的天气与营业状态重跑过去的搜索

### 出游分析智能体 — where2play-agent

- 使用 play-places-mcp 与 play-context-rag 分析候选
- 考虑活动偏好、年龄段、天气、距离、营业状态、室内/室外与时间预算
- 区分已确认的地点事实、评估与建议；不得将猜测表述为安全认证或官方年龄限制

### 为什么选这次出游

- 针对所选选项的页面：匹配理由、天气说明、取舍、附近备选、来源、最近更新与置信度
- 可就所选地点或「要是下雨呢？」对话（选择保持在会话上下文中）
- 智能体提示词存放在独立、纳入版本控制的文件中

### 区域快照

- 针对所选区域或集群的页面：游玩选项密度、天气摘要、主要约束、来源、最近更新与置信度
- 可就所选区域对话（区域保持在会话上下文中）
- 智能体提示词存放在独立、纳入版本控制的文件中

### 群组模式

- 在同一会话中收集多名参与者的简短投票：活动类型、精力、室内/室外偏好
- 合并硬约束；按共同契合度排序
- 群体无法收敛时显示分歧说明

### 游玩情境 RAG — play-context-rag

- 知识库：活动类型启发式、天气适宜性模式与年龄段出游说明
- 应用启动时加载通用知识；进入新城市或新场馆类型时按需加载本地说明
- 优先来源可靠的资料；条目在可用时应含来源与日期
- 不得将 RAG 内容当作医学、托育或法律安全建议

### 数据质量

- 始终显示地点与天气信息的最近更新时间
- 标记过期、不完整、不可用或冲突的数据；区分用户偏好、地点事实与模型建议
- AI 推荐不得表述为场馆官方承诺或安全保证
- 单一提供方故障不得拖垮整个应用

### 性能

- 附近搜索与天气加载时立即展示已知收藏
- 满足「找点什么」、详情、区域快照与 AI 响应的时延目标
- 缓存须带最近更新时间；不得将缓存的营业/关门或天气标为有保证的实时状态
- 使用超时、重试与回退；避免不必要的重复 API/MCP/RAG/LLM 调用

## 成功定义

用户能一次设好游玩偏好，快速得到少量合适的附近出游选项，理解天气与时间上的取舍及其来源与置信度，用自然语言追问，并准备出发——同时在到达前仍核对场馆自己的营业时间、规则与安全告示。
[/terminal][/vc_column_text][/vc_tta_section][vc_tta_section title="通用技术规格" tab_id="1784891330755-10c5001f-d14e"][vc_column_text css=""]
<h4 style="font-size: 12pt;"><b>通用技术栈定义，所用到的 API-key 在公用文档中共享，用后即焚</b></h4>
[terminal markdown]
# 技术栈与依赖

跨项目共用。密钥清单见 keys-cn.md；运行时放在 `.env.local`（切勿提交密钥文件到公共仓库）。

面向**中国大陆**与**香港**；本文仅保留在该地区可用的服务。
## 技术栈

| 类别 | 技术 | 版本 |
| --- | --- | --- |
| 框架 | Next.js（App Router） | 16.2.11 |
| UI / 语言 | React · TypeScript | 19.2.4 · 5.9.3 |
| 样式 | Tailwind CSS | 4.3.1 |
| 状态 / 表单 | React Query · Zustand · RHF + Zod + `@hookform/resolvers` | 5.101.1 · 5.0.14 · 7.80.0 + 4.4.3 + latest |
| 存储 | 本地 JSON（`data/`）— 无数据库 | — |
| AI | openai SDK → 通义千问 DashScope compatible-mode | 6.39.0 |
| 测试 | Vitest · RTL · Playwright | 4.1.9 · 16.3.2 · 1.61.1 |

## 最小依赖策略

- 尽量少用依赖——优先平台能力、标准库与现有技术栈，再考虑新增包。
- 保持架构干净整洁：不为「以防万一」引入可选库。
- **存储：仅使用 `data/` 下的本地 JSON 文件。禁止使用数据库**（无 Postgres、MongoDB、Prisma、SQLite 服务端等）。

## 注册源

`npmjs.org` 在中国大陆与香港往往较慢或被拦。安装包请使用阿里云 npmmirror：

```bash
npm config set registry https://registry.npmmirror.com
# 或单次：
npm install --registry=https://registry.npmmirror.com
```

## UX 性能

- 目标：每个区块在 **10 秒内**就绪
- 并行请求；各块完成后即流式/渲染
- 每区块超时 ≤10 秒（上游过慢时使用本地降级）

## 第三方 API / MCP / 服务

### LLM

| 服务 | 用途 | 鉴权 / 密钥 | Base URL / 端点 | 其他 |
| --- | --- | --- | --- | --- |
| **DashScope（通义千问）** | LLM 对话、JSON 生成、嵌入、文生图 / 图像编辑 | Key `QWEN-API-KEY` · 环境变量 `DASHSCOPE_API_KEY` | OpenAI 兼容：`https://llm-xcw25ck2bdvchrw4.cn-beijing.maas.aliyuncs.com/compatible-mode/v1` · 原生：`https://llm-xcw25ck2bdvchrw4.cn-beijing.maas.aliyuncs.com/api/v1` | Workspace `llm-xcw25ck2bdvchrw4` · 区域 `cn-beijing` · 对话 `qwen-plus`（降级 `qwen-flash` / `qwen-turbo`）· 图像 `qwen-image-2.0` 经原生 `…/services/aigc/multimodal-generation/generation` · 对话用 `openai` SDK · **中国大陆 / 香港默认 LLM** |

### 地图

| 服务 | 用途 | 鉴权 / 密钥 | Base URL / 端点 | 其他 |
| --- | --- | --- | --- | --- |
| **高德地图（AMap）** | 中国地图：地理编码、地点搜索、周边 POI、路线、JS 地图；亦用于地点/餐厅等信息补充（替代 Tripadvisor） | Key `GOOGLE-MAP-API-KEY` · 环境变量 `AMAP_API_KEY` | [高德开放平台](https://lbs.amap.com/) REST / JS API · 例：周边 `…/v3/place/around`、关键词 `…/v3/place/text`、详情 `…/v3/place/detail` | **中国本地图与地点数据 — 唯一来源** |
| **Google Maps MCP for China（Cloudflare Worker）** | 经 MCP 使用 Google Maps 工具（避免直连 Google） | Bearer `GOOGLE-MAP-CHINA-MCP-KEY` · 环境变量 `GMAPS_MCP_BEARER` | MCP URL `https://maps-mcp.woodensword.studio/mcp` · 环境变量 `GMAPS_MCP_URL` | Streamable HTTP MCP 代理；在仍需 Google 数据时使用 |

### 天气

| 服务 | 用途 | 鉴权 / 密钥 | Base URL / 端点 | 其他 |
| --- | --- | --- | --- | --- |
| **Open-Meteo** | 通用天气预报（气温、天气代码、湿度、风） | 无 | `https://api.open-meteo.com/v1/forecast` | 示例参数：`current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m` |

### 航班

| 服务 | 用途 | 鉴权 / 密钥 | Base URL / 端点 | 其他 |
| --- | --- | --- | --- | --- |
| **AviationStack** | 全球客运航班搜索与实时/计划状态（主用航班数据源） | Key `AVIATIONSTACK-KEY` · Query `access_key` · 环境变量 `AVIATIONSTACK_ACCESS_KEY` | `https://api.aviationstack.com/v1` | 主用全球客运航班搜索与状态源 · 密钥见 [`keys-cn.md`](./keys-cn.md) |
| **OpenSky Network** | 机场进出港、空中状态向量 | OAuth2 客户端凭证（自 2026-03-18 起必需）；匿名限额更低 · 环境变量 `OPENSKY_CLIENT_ID`、`OPENSKY_CLIENT_SECRET` | `https://opensky-network.org/api` | 登机口/行李较弱；部分地区（如中国大陆）覆盖较薄 · [REST 文档](https://openskynetwork.github.io/opensky-api/rest.html) |
| **aviationweather.gov** | 航空天气：METAR、TAF、SIGMET、机场/站点信息 | 无 · 设置自定义 `User-Agent` | `https://aviationweather.gov/api/data` | 例：`…/metar?ids=KMCI&amp;format=json` · ≤100 次/分钟 · [文档](https://aviationweather.gov/data/api/) · **不能**替代 Open-Meteo 的通用预报 |
| **FAA ASWS** | 美国机场延误、地面停止、地面延误计划 | 无（公开） | `https://soa.smext.faa.gov/asws` · 状态 UI [nasstatus.faa.gov](https://nasstatus.faa.gov/) | 仅限美国 |
| **FlightAware AeroAPI** | 可选的更丰富航班跟踪 / 机场看板（付费降级） | Header `x-apikey` · 环境变量 `AEROAPI_KEY` | FlightAware AeroAPI v4 · 可选社区 MCP 如 `cssnr/flightaware-mcp` | 免费 Personal 约 500 次/月 · 超出需付费 |
| **飞常准 VariFlight MCP** | 经 MCP 提供偏中国的航班状态/天气/票价工具 | API key 来自 [mcp.variflight.com](https://mcp.variflight.com) · 环境变量 `VARIFLIGHT_API_KEY` | npm `@variflight-ai/variflight-mcp` · [github.com/variflight/variflight-mcp](https://github.com/variflight/variflight-mcp) | **暂缓 — 现阶段勿用。** 试用：约 100 次免费调用或 ¥50 额度；其后付费 |

### 市场数据

| 服务 | 用途 | 鉴权 / 密钥 | Base URL / 端点 | 其他 |
| --- | --- | --- | --- | --- |
| **Finnhub** | 股票行情、公司新闻、市场日历与基础财务数据 | Key `FINNHUB-KEY` · Query `token` · 环境变量 `FINNHUB_API_KEY` | `https://finnhub.io/api/v1` | 例：`GET /quote?symbol=AAPL&amp;token=…` · [文档](https://finnhub.io/docs/api) · |

### 邮件

| 服务 | 用途 | 鉴权 / 密钥 | Base URL / 端点 | 其他 |
| --- | --- | --- | --- | --- |
| **Resend**（或 SMTP） | 事务性邮件（如密码重置、引导邮件） | Key `RESEND-API-KEY` · 环境变量 `RESEND_API_KEY`（或 `SMTP_URL`） | Resend API / SMTP 主机 | 测试发件人可用 `onboarding@resend.dev` · `import { Resend } from 'resend'` · 密钥见 [`keys-cn.md`](./keys-cn.md) |

### 趣味用途

| 服务 | 用途 | 鉴权 / 密钥 | Base URL / 端点 | 其他 |
| --- | --- | --- | --- | --- |
| **Pandorium MCP** | 星座 / 本命盘 / 行星位置与行运 | 无 | `https://pandorium.app/mcp` | Streamable HTTP（JSON-RPC POST，SSE `data:`）· [文档](https://github.com/Naitellos/pandorium-mcp) · 工具含 `get_planet_positions`、`calculate_natal_chart`、`get_current_transits` |
| **TCGdex** | 宝可梦 TCG 目录与市场价格（TCGPlayer USD、Cardmarket EUR）；卡牌搜索、系列、图片、短期价格趋势（avg1/7/30） | 无 | `https://api.tcgdex.net/v2/{lang}` 例：`…/en/cards/{id}` · 搜索 `…/en/cards?name=charizard` | 开源 · 无需密钥 · [文档](https://tcgdex.dev/) · 冒烟测试 2026-07-24：约 0.6s，卡牌详情含定价 · TCG 交易/价值分析 MVP 优先 |

### 环境变量清单

```bash
# LLM
DASHSCOPE_API_KEY=

# 地图 / 地点（高德）
AMAP_API_KEY=
GMAPS_MCP_URL=https://maps-mcp.woodensword.studio/mcp
GMAPS_MCP_BEARER= # 从 keys-cn.md / 公用文档获取，勿提交真实密钥

# 市场数据
FINNHUB_API_KEY=

# 航班 / 邮件
AVIATIONSTACK_ACCESS_KEY=
OPENSKY_CLIENT_ID= # keys-cn 未收录 · 未配置
OPENSKY_CLIENT_SECRET= # keys-cn 未收录 · 未配置
AEROAPI_KEY= # keys-cn 未收录 · 可选
RESEND_API_KEY=
# SMTP_URL= # 可选，替代 Resend
# VARIFLIGHT_API_KEY= # 暂缓 — 现阶段勿用

# KEY-NOT-REQUIRED：Open-Meteo、Pandorium、aviationweather.gov、FAA ASWS、TCGdex
# 权威密钥清单见 keys-cn.md
```

[/terminal][/vc_column_text][/vc_tta_section][/vc_tta_tabs][vc_column_text css=""]
<h4 style="font-size: 14pt;"><strong>Step 2 - 在 IDE 中初始化工程</strong></h4>
<ul>
 	<li style="font-size: 12pt;"><b>新建目录 ~/sdd/{PROJECT-NAME}</b></li>
 	<li style="font-size: 12pt;"><b>新建子目录 ~/sdd/{PROJECT-NAME}/specs</b></li>
 	<li style="font-size: 12pt;"><b>创建业务需求文档：~/sdd/{PROJECT-NAME}/specs/xxx-brd.md, 将上面的业务需求复制进去并保存</b></li>
 	<li style="font-size: 12pt;"><b>创建技术规格定义文档：~/sdd/{PROJECT-NAME}/specs/tech-stack.md, 将上面的技术规格复制进去并保存</b></li>
</ul>
[/vc_column_text][vc_column_text css=""]
<h4 style="font-size: 14pt;"><strong>Step 3 - 配置 IDE 以及所需的规则、技能</strong></h4>
<ul>
 	<li style="font-size: 12pt;"><b>和你的伙伴一起修改 tech-spec.md, 仅保留必须用到的依赖项</b></li>
 	<li style="font-size: 12pt;"><b>确保需要的规则、技能已经加载</b></li>
 	<li style="font-size: 12pt;"><b>在 IDE 中确认技术栈可用，输入以下指令</b></li>
</ul>
[terminal markdown]
# 根据 tech-spec.md 完成所需的依赖项安装
# 并验证所需的第三方API/MCP/服务等依赖项都可用
[/terminal][/vc_column_text][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-top: 24px; padding-top: 16px; border-top: 1px solid #e5e5ea;"><a style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #f5f5f7; color: #6b7280; border-radius: 6px; text-decoration: none; font-size: 14px; font-weight: 500;" href="#page-top">↑ 返回顶部</a></div>
[/vc_column_text][/vc_column][/vc_row][vc_row][vc_column][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works">返回首页</a></div>
[/vc_column_text][/vc_column][/vc_row]