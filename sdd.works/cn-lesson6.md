[vc_row][vc_column][vc_column_text css="" el_id="page-top"]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works">返回首页</a></div>
[/vc_column_text][vc_column_text css="" el_id="tools-prep-top"]
<div class="sdd-lesson">
<h1><span style="font-size: medium;">工作流 / Workflow</span></h1>
<p style="font-size: 12pt;"></p>

</div>
[/vc_column_text][vc_column_text css=""]
<h4 style="font-size: 14pt;"><strong>练习 - 根据前一个练习整理出来的步骤：</strong></h4>
<ol>
 	<li style="font-size: 12pt;"><b>编写 Functional Spec</b></li>
 	<li style="font-size: 12pt;"><b>编写详细需求/用户故事地图</b></li>
 	<li style="font-size: 12pt;"><b>UI设计并开发界面原型</b></li>
 	<li style="font-size: 12pt;"><b>评审原型，反馈AI调整功能文档</b></li>
 	<li style="font-size: 12pt;"><b>制定测试策略和DoD</b></li>
 	<li style="font-size: 12pt;"><b>按不同组件完成technical design</b></li>
 	<li style="font-size: 12pt;"><b>规划 MVP 开发批次</b></li>
 	<li style="font-size: 12pt;"><b>完成功能开发</b></li>
 	<li style="font-size: 12pt;"><b>Retrospective</b></li>
</ol>
<h4 style="font-size: 12pt;"><strong>编写一个新功能开发的工作流定义文件 new-feature.md</strong></h4>
[terminal markdown]

---
name: new-requirement
description: 新功能实现的 SDD 工作流 — 引导完成规格编写、TDD 开发与 DoD 验收
triggers:
- 用户说「开发新功能」「新需求」「implement feature」「add feature」
- 用户调用 /new-requirement
- 用户开始一项新功能开发任务
---

# 新需求工作流

按 SDD（规格驱动开发）流程实现新功能。

## 步骤 0：确定功能类型与范围

开始前先明确：
- 这是**全新功能**，还是**已有功能的子功能/用户故事**？
- 功能名称是什么？（用于文件夹/文件命名）
- **列出该功能下的全部用户故事** — 与用户确认后再继续

**全新功能**：创建 `specs/../feature-stories.md
**子功能 / 用户故事** ： 更新已有的 `specs/../parent-feature-stories.md

&gt; 依据 `Incremental Delivery` 规则：**一次只实现一个用户故事**。
&gt; 列出全部用户故事后，询问用户：「我们从哪个用户故事开始？」

## 步骤 1：编写需求规格定义
根据业务需求文档(Business Requirement Document, BRD) xxx-brd.md， 编写更具体的业务
### **全新开始一个空白工程**：
```
# 分析产品业务需求 (specs/.../xxx-brd.md), 编写需求规格，写入 specs/.../xxx-function-spec.md
## 第一部分：文档开头列出 Product Backlog 表格:
- 序号，自然序列
- 功能编号，模块缩写-功能编号，例如账号管理模块下的第一个功能，编号可以设为 ACCT-01
- 组件(app/MCP/agent/RAG, 如果一个功能既用到app又用到MCP，那么应该拆分为两个功能)
- 功能名称
- 功能简介
- 链接到用户故事地图(stories.md, 后续补充)
- "MVP批次" ，在第几批MVP中开发，默认为 TBD
- 状态 (ToDo/Done)
## 第二部分：按顺序编写各功能的需求规格
## 颗粒度：应保持适中，细节留待后续用户故事地图部分补充
- 合适颗粒度的例子：
注册账号
重设账号
根据上传的照片查询宝可梦卡片

```
### **在在建工程中新增功能**：
在现有的 specs/.../xxx-function-spec.md 对应的位置补充新增功能的信息

## 下一个步骤...

[/terminal][/vc_column_text][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-top: 24px; padding-top: 16px; border-top: 1px solid #e5e5ea;"><a style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #f5f5f7; color: #6b7280; border-radius: 6px; text-decoration: none; font-size: 14px; font-weight: 500;" href="#page-top">↑ 返回顶部</a></div>
[/vc_column_text][/vc_column][/vc_row][vc_row][vc_column][vc_column_text css=""]
<div class="sdd-lesson" style="text-align: left; margin-bottom: 16px;"><a class="sdd-btn-home" href="https://sdd.works">返回首页</a></div>
[/vc_column_text][/vc_column][/vc_row]