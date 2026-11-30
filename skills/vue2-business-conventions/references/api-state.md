# 接口、数据流、路由与状态

来源编号与范围见evidence.md；标记契约的条目不属于可盲搬的个人偏好。

- API分域具名export const，接params/data，直接return axios.request；页面负责交互、结果赋值与刷新。复用已有apiObj/请求实例，不在页面新建Axios。（E7；六文件571个导出及571次request，高）
- **接口分组与注释（用户明确约定）**：同一 API 文件内按实际使用页面归类，跨页面复用的接口归入共用组。分组标题用 `/** ... */` 块注释；每个接口定义前用单行 `//` 简述中文用途，不为单个接口使用块注释。
- `author`、`pageName`、`usePage` 仅作定位信息，不伪造作者。`operate(data,urlPath)` 只有接口确有增改分支时采用，不为单端点泛化。（E7:18,71–108，中高）
- **请求契约**：BASE_URL、Authorization/token来源、params/data、JSON/qs编码、方法与路径均以目标接口为准。源项目POST多但有其他方法；不复制地址/token/字典常量。（E7，高）
- **响应契约**：源封装返回{data,status}，blob另带headers；普通列表常见res.data.code==='200'，res.data.data含data/total，另有code===200。增改有的还需data.success。先核对成功码类型、数据层级、失败提示再写条件。（E2:384–387、E5:1891、E8:109–113，高）
- **分页契约**：源列表offset为1起页码，limit=pageSize，totalPage常存总条数，不是页数。不能因含offset就改为记录偏移；目标新页优先既有表格props和API定义。（E2:204–221,373,385、E3:391、E4:229，高（项目内））
- 通用错误/认证失效由拦截器处理；页面负责特定业务错误及loading收尾。catch少不是风格；新增代码必须使reject后能恢复操作，失败不盲目关弹窗，避免重复错误消息。（E8:61–127；catch25/122、finally1/122，质量修正不冒充高频）
- 展示派生用computed，联动才watch；查询表格表单留data，跨页面用户/菜单/页签接Vuex既有模块和mapActions，不把全部请求结果全局化。（E2:180,190、E10–E11，中高）
- 权限reqPermissionButtons({menuId:this.$route.meta.id})后映射menuName，由hasPermission控制按钮。按钮名称与后端一致；前端隐藏不代替服务端鉴权。（E2:194–202、E3:179、E4:201；71/122，高）
- 路由新增同时核查动态菜单、权限、页签和keep-alive。缓存include来自tagNavList和meta.notCache，组件name需匹配最终route.name；不为统一名字破坏缓存。（E10，中高）
- Cookie的projectName前缀、系统切换和登录态用现有封装；普通业务页不复制认证逻辑。util里notCache两分支false等历史疑点需按任务验证，不当作新代码范式。（E10，中）
