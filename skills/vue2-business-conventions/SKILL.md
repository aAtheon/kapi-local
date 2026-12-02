---
name: vue2-business-conventions
description: 在 Vue 2、Vuex 3、Vue Router 3 业务前端任务中，按目标项目的配置和相邻页面匹配代码格式、组织和交互习惯。新建页面先选参考页，不用于迁移其他技术栈。
---

# Vue 2 项目主流风格

用户选择先提炼整个多作者项目的主流风格。技能覆盖可观察习惯，不宣称所有规则都是用户本人独有习惯。原项目无需在场；规则、证据和脱敏骨架随技能迁移。

## 按任务读取

先检查目标项目指令、格式配置和同业务域相邻页面/API/公共组件。目标契约与局部现状优先，新模块再采用主流默认。

- 新建或重写页面时，动手前必读 [新页面格式与检查](references/style-quality.md#新页面格式与检查)。优先使用用户指定的参考页，否则从同业务域选最相近的已跟踪页面；开工前说明参考页与关键写法，交付前按区块对照。
- 每次写代码先读 [命名](references/naming.md)，不要只学结构漏掉变量和方法名。
- 列表、弹窗、复用组件：读 [组件与交互](references/components-interaction.md)。
- 请求、权限、路由、状态：读 [接口与状态](references/api-state.md)。
- 样式、注释、导入、构建验证：读 [样式与质量](references/style-quality.md)。
- 新模块再参考 [脱敏骨架](references/portable-examples.md)，接口与组件契约要适配目标项目。
- 需要核对规则强度或冲突时读 [统计证据与来源](references/evidence.md)，不必一次加载全部参考。

## 决策默认

使用 Vue 2 Options API/JavaScript，按业务域组织view/components/api，优先已有工具与组件，不引入新架构来模仿风格。命名采用业务英文+角色：handle动作、init初值、get/load取数、req/operate接口；实际名称以命名参考和邻近页面为准。

data按查询、表格列、分页、loading、弹窗表单分组。区分正在编辑的查询条件与已执行查询的快照，变量名和数据形态跟随目标模块，例如 search/searchInfo 或独立字段/findData。API函数组织请求，页面处理展示与操作；接口方法、编码、成功码、分页含义是协议而非个人偏好，不能硬搬。

维持局部组件库、插槽、ref、事件与Less/scoped；Promise.then与async/await并存，跟随目标模块。不要复制错拼名、错误缓存逻辑、丢失异常收尾、废弃代码或调试输出。专业正确性优先于表面相似。

完成时核查本次涉及的命名、查询快照、分页、表单校验、取消不污染原行、失败loading收尾、成功刷新及权限/缓存。通用协作和编程规则由coding-practice负责。
