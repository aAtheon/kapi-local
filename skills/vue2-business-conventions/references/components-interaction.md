# 组件与交互

来源E编号、频率与强度见evidence.md。

- SFC沿用template/script/style和Options API；data/components/computed/生命周期的顺序在样本间不同，保持局部顺序不强制重排。（E2–E6，高）
- data以中文短注释分loading、分页、搜索、表格、弹窗；initSearchInfo/initFormModalData/initColumns/initFormModalDataRules返回初值并供重置复用，避免共享对象。（E2:130、E6:64；工厂83/122，高）
- 树+表优先已有RowColLayout的left/right插槽；VxeTablePage接columns/tableData/totalPage/currentPage，searchBox和handle插槽承载操作，分页事件回传currentPage和pageSize。具体props/事件签名先读目标组件，不凭名字猜。（E3:3–74、E9，高）
- 区分输入草稿和已执行查询，按目标模块沿用 search/searchInfo 或独立字段/findData 等写法。handleSearch校验/复制输入再重置页码并加载；翻页保持已提交条件，不让未点击搜索的输入生效。目标页明确另有交互时以其为准。（E2:224、E3:356、E4:213；58/122，中高）
- 查询/导出/删除/提交各有loading，按钮配“搜索中…”等反馈；无数据禁用相关操作，不用一个loading阻塞全部动作。（E2:134、E3:57–64，高）
- 新增用init工厂，编辑先deepCopy(row)；ref+model+rules校验后请求，业务成功再关闭/刷新，失败保留输入。取消重置校验与表单。nextTick用于弹窗DOM/ref或布局已更新之后，不机械包所有状态赋值。（E2:503–602、E4:276,341；deepCopy74/122，高）
- 删除先检查选择，再$Modal.confirm；结果使用$Message，避免和拦截器重复提示。保留本页图标、Tooltip与操作权限习惯。（E4:375–402、E5:2427，高）
- 组件props有类型，对象/数组默认工厂；$emit通知父页，ref调用已有表单/表格/树方法，局部状态留在本页，不为复用新造事件总线。（E9:33–125,181–210，中高）
- created初始化状态和权限；mounted/nextTick做DOM布局/树/表格高度。自己注册的resize、计时器及图表地图实例配对清理；缓存页另核查activated/deactivated，勿清理别人的资源。（E2:183,609–619；销毁钩子62/122，中高）
- 排序normal处理、字典code/value、日期起止约束、导入批处理/导出blob按相邻业务契约实现。大屏或超大设备页不是普通CRUD的新页模板，不复制其全部状态。（E2:373–380,542、E3:29–47、E5:1941，中）
