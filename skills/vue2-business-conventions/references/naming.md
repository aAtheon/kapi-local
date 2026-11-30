# 命名：写代码前读取

基于项目主流，未确认用户个人作者归属。频率为src/view的122个Vue文件静态命中数；引用缩写在末尾，范围与全局冲突规则见evidence.md。

| 要素 | 默认选择与实际边界 | 来源 / 强度 |
| --- | --- | --- |
| JS变量/方法 | lowerCamelCase，业务英文词+对象角色，不用通用rows/items替换现有业务名 | V:98,294 / 高 |
| 事件方法 | handleAdd/handleUpdate/handleDel/handleSearch，长业务动作如handleOpenValve；不是所有函数都handle | V:145,155,200,241；R:1114；handleSearch87文件 / 高 |
| 取数方法 | getTableListData、getRoleTableListData、getDmaRegionTreeData；部分页loadTableData，新子页fetchTableData，不强制改旧名 | V:294；P:330,358；R:746 / 高，局部优先 |
| API函数 | req+业务+用途，reqManufacturerData/reqRemoveManufacturer；增改operateManufacturerData；已有getCommonCompanyTree保留 | V:80–82；N:207 / 高 |
| 初始化 | initFormModalData/initFormModalDataRules/initColumns/initPageSize/initCurrentPage，data/重置复用；简单常量可直接写 | V:98–113；R:604 / 高 |
| 表数据/列 | tableData主流（64文件）、tableList次之（24）；columns/initColumns；子表加业务前缀如payingListDataColumns | V:108–109；N:117–118；C:371 / 高 |
| 分页 | currentPage/pageSize/totalPage；totalPage常存总条数，依表格契约维护但不扩散误导语义 | V:111–113,314；N:111–112 / 高（源项目） |
| 选择项 | 既有currentRow/currentRowId可能为数组，保持调用契约；新独立模块可明确selectedIds，勿故意用单数存集合 | V:94–95,138–141；C:306 / 高/边界 |
| 查询 | search输入草稿、searchInfo提交快照；searchValue/searchCompanyId等局部条件并存，不新统一为queryParams | V:104–105,114–115,242；N:113–114；searchInfo58文件 / 高 |
| 表单 | formModalData/formModalDataType/formModalDataRules，ADD/UPDATE判别；局部formDataRules保留 | V:98–100,151,161；C:325 / 高 |
| 弹窗 | modalVisible/modalTitle，多个弹窗加业务名如modalSettingVisible；isVisibleModal也存在，不统一isXModalOpen | V:101–102；C:295,323；E2:141 / 高 |
| loading | is<Action>Loading如isSearchLoading/isSubmitLoading；tableLoading/isTableLoading并存；嵌套isSubmitSavePayingListLoading可保留具体语义 | V:89–93；N:121,128；C:372；isSearchLoading85文件 / 高 |
| 其他布尔 | Visible/Loaded后缀与has/can/is族按语义，不全加is | V:102,133；R:686 / 中 |
| ID/集合 | Id/Ids，字段照后端；不发明QxFp等新拼音缩写，旧缩写只继承；parmas拼错不模仿 | V:212；T:166；C:1069 / 中 |
| 多区块变量 | 业务范围+通用角色，可长如payingListCurrentPage；不要为短名引入无需求的状态容器 | C:367–372；R:1153 / 高 |
| 临时词 | params/res/data/msg、row/index/selection、val/pageSize常见；response也有；不要求临时变量全长名 | V:137,171,177,179,265；R:759 / 中 |
| 文件/目录 | kebab-case为基底，waterMeter-management/下划线存量保留；新文件跟同域，不故意混用 | V路径、R路径 / 高 |
| 组件name | snake_case/kebab/Pascal都有；vendor_management、noise-detection、RealTimeData，缓存匹配优先 | V:86；N:79；R:541；T:86 / 高 |
| 组件/标签 | PascalCase导入标识，库组件PascalCase与自定义kebab标签共存 | N:3–11,67–70 / 高 |
| ref/emit | searchForm/formModalData/zTreeBox；事件change、handleObtainNodes等按既有签名，不强制update:modelValue | V:6,148；T:29,167；P:156 / 中 |
| CSS类 | 业务kebab-case+公共工具类，例如noise-detection main-page-row、common-item-box、mb8 mr10；不强制BEM/Tailwind | N:3–6；T:2 / 高 |
| Vuex/路由 | mutation set+目标；action reqPermissionButtons/mapActions；路由模块systemSetting.js，而path/name下划线仍有 | src/store/module/user.js:53,56；V:122–128；src/router/router/systemSetting.js:28 / 中（可能框架约定） |

const _this=this与then在86文件出现，修改旧模块沿用；新子页也用async/await，无须为相似性增加冗余_this。空字符串/数组/false用于空字段/集合/状态，不将协议空串机械改null。可选链等语法已有使用，不把Vue2误解为禁止所有新语法。中文短注释/2空格/单引号/无分号见style-quality.md。

## 来源缩写（均相对源项目）

- V：`src/view/system-setting/basic-configuration/vendor-management.vue`
- C：`src/view/system-setting/permission-configuration/company-management.vue`
- N：`src/view/technological-innovation/technical-innovation/noise-detection.vue`
- R：`src/view/zone-measurement/data-statistics/householdTable-data-statistics/components/real-time-data.vue`
- T：`src/view/zone-measurement/electronic-interchange/meter-reading-interface/components/region-filter-tree.vue`
- P：`src/view/zone-measurement/platform-management/personnel-management.vue`

单样本编号不表示个人作者身份。console.log存量56行/22文件（含注释）、拼错name/变量、未关闭loading、不齐排版及遗留代码不写进默认生成行为。
