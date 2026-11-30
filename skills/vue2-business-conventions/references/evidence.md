# 范围、统计与证据

规则来自对一个多作者 Vue 2 项目的只读抽样。下方路径为参考项目内的相对路径，仅用于标记证据。

扫描src中362个Vue文件。业务频率母体为src/view下122个Vue（含内嵌组件，不是122个路由），主域zone-measurement62、operation-maintenance16、system-setting16、zone-metering14、technological-innovation4，其余登录/错误/大屏。全src仅计规模；业务规则不从第三方/生成产物或tests模板提取。统计是文本特征命中的文件数，不是AST分析，也不能证明命中代码正确。跨域抽样与配置共同决定置信度。

| 特征 | 命中文件/122 | 解释及强度 |
| --- | --- | --- |
| data / init工厂赋值 | 114 / 83 | Options API与可重置状态，高 |
| created / mounted / computed / watch | 88 / 89 / 46 / 37 | 按需组织，不生成空钩子，中高 |
| beforeDestroy或destroyed | 62 | 释放所拥有资源，中 |
| API导入 / then / await | 103 / 89 / 40 | 分层请求与异步写法并存，高 |
| handle方法 / const _this=this | 112 / 86 | 前者主流；后者无需新代码机械引入，高/中 |
| searchInfo / deepCopy | 58 / 74 | 查询快照与编辑隔离，高 |
| $refs / $nextTick | 101 / 100 | DOM及表单对接，高；不能所有赋值都包nextTick |
| reqPermissionButtons / $Message / $Modal | 71 / 83 / 38 | 权限与交互体系，高 |
| row-col-layout / vxe-table-page | 48 / 44 | 常用但非唯一布局，高 |
| 旧slot语法 / .sync | 97 / 2 | 组件契约，sync仅局部 |
| scoped / Less / 深层选择器 | 117 / 113 / 89 | 局部Less主流，高 |
| 工具间距类 / 中文行注释 / $t | 97 / 114 / 71 | 工具样式、业务说明和国际化，高 |
| catch / finally | 25 / 1 | 缺失异常收尾不作为风格 |
| 直接$store / $eventbus | 2 / 0 | view子树局部状态不随意全局化，中 |

六个src/api/data分域JS（leadershipCockpit、onlineMonitoring、operationMaintenance、systemSetting、technologicalInnovation、zoneMeasurement）具名导出数21/380/70/86/10/4，合计571，与各自axios.request次数相同；POST数1/370/69/83/7/1。说明请求函数封装普遍，不能把POST当唯一方法。

## 来源索引

以下均为源项目相对路径，行号固定于上述快照。高=配置/多域重复，中=局部场景或基础设施契约。主题参考中的E编号引用此表；命名参考另附直接行号。

| ID | 文件与行号 | 支持范围 / 置信度 |
| --- | --- | --- |
| E1 | `.editorconfig:4`、`.eslintrc.js:4,15`、`package.json:6,45,71`、`vue.config.js:28,32` | 格式、工具链及别名 / 高 |
| E2 | `src/view/system-setting/basic-configuration/gateway-management.vue:130,183,194,224,369,399,503,567,577,609,616,623` | 状态工厂/查询/权限/表单/布局/清理，局部中，多域共性高 |
| E3 | `src/view/operation-maintenance/operation-inMaintenance/undervoltage-statistics.vue:3,23,27,57,81,158,179,356,391,593` | 分栏/表格/插槽/日期/分页/反馈 / 高 |
| E4 | `src/view/zone-measurement/platform-management/role-management.vue:106,120,184,201,213,229,276,381,440` | 跨域拷贝/权限/操作 / 高 |
| E5 | `src/view/zone-metering/archives-management/device-management.vue:1387,1447,1471,1537,1891,1941,2031,2427` | 大页、数字成功码、特殊交互 / 中，不复刻体量 |
| E6 | `src/view/technological-innovation/technical-innovation/secondaryIp-dataOnline.vue:46,64,113,118,133,247,270,283,521` | 第五业务域交叉样本 / 高 |
| E7 | `src/api/data/systemSetting.js:7,71,83,95`、`src/api/data.js:7,18` | 具名请求/API注释/具体契约 / 高 |
| E8 | `src/libs/axios.js:61,84,109,113,114,127` | 返回包装、blob、错误认证拦截 / 高（项目内） |
| E9 | `src/components/common-component/vxe-table-page.vue:30,33,127,178,181,194,223,228,241` | props工厂/事件/DOM时机 / 高（该组件） |
| E10 | `src/components/main/main.vue:43,182`、`src/libs/util.js:653`、`src/router/index.js:50,74,109` | 缓存/菜单/Cookie契约 / 中 |
| E11 | `src/main.js:5,11,13,20`、`src/store/module/app.js:41` | UI混用/全局样式/状态模块 / 高（项目内） |
| E12 | `tests/unit/HelloWorld.spec.js:3`、`tests/e2e/specs/test.js:3`、`package.json:10,71` | 模板测试/测试插件缺口 / 高 |

冲突优先级：目标适用指令与配置 > 当前同域契约及格式 > 本技能高频默认 > 单样本细节。混合命名、数字/字符串code、模板缩进和组件库差异跟随局部，不顺手统一。util的notCache两分支都赋false、未清loading、吞异常、拼错变量与遗留注释块是风险，不是范式。本次未运行源项目构建/测试、安装依赖或修改源码。
