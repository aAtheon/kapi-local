# 脱敏骨架

这是可移植的小型正例，不是源业务源码。UI组件、api别名、错误反馈与成功结构必须先适配目标环境。假定目标已有Vue2、view-design、deepCopy工具和统一axios封装；示例stub不发真实网络请求。

## API stub：src/api/data/exampleRecord.js

```js
// 示例接口：待实际接口接入时保持导出签名，核对协议再替换实现
export const reqExampleRecordData = (params) => {
  return Promise.resolve({
    status: 200,
    data: { code: '200', data: { data: [], total: 0 } }
  })
}

export const operateExampleRecordData = (data, urlPath) => {
  return Promise.resolve({
    status: 200,
    data: { code: '200', data: { success: true }, msg: '' }
  })
}
```

真实API的结构风格为具名函数return axios.request({url,method,data/params})，复用目标服务前缀与认证来源。urlPath仅在后端支持增改分支时保留；这里不提供部署地址或虚构凭据。

## 页面核心逻辑（Options API片段）

```js
import { deepCopy } from '@/libs/util'
import {
  reqExampleRecordData,
  operateExampleRecordData
} from '@/api/data/exampleRecord'

export default {
  name: 'example_record', // 实际页面需匹配路由/缓存名
  data () {
    return {
      // 查询与表格
      search: this.initSearchInfo(),
      searchInfo: this.initSearchInfo(),
      tableData: [],
      columns: this.initColumns(),
      currentPage: 1,
      pageSize: 20,
      totalPage: 0,
      isSearchLoading: false,
      isTableLoading: false,
      // 新增修改
      modalVisible: false,
      modalTitle: '',
      formModalDataType: 'ADD',
      formModalData: this.initFormModalData(),
      formModalDataRules: {
        name: [{ required: true, message: '请输入名称', trigger: 'blur' }]
      },
      isSubmitLoading: false
    }
  },
  mounted () {
    this.getTableListData()
  },
  methods: {
    initSearchInfo () { return { name: '' } },
    initFormModalData () { return { id: '', name: '' } },
    initColumns () { return [{ title: '名称', key: 'name' }] },
    handleSearch () {
      this.searchInfo = deepCopy(this.search)
      this.currentPage = 1
      this.isSearchLoading = true
      return this.getTableListData()
    },
    handleCurrentPageChange (currentPage, pageSize) {
      this.currentPage = currentPage
      this.pageSize = pageSize
      return this.getTableListData()
    },
    getTableListData () {
      this.isTableLoading = true
      const params = {
        ...this.searchInfo,
        offset: this.currentPage, // 此例协议为页码，非记录偏移
        limit: this.pageSize
      }
      return reqExampleRecordData(params).then(res => {
        if (res.status !== 200 || res.data.code !== '200') {
          throw new Error(res.data.msg || '查询失败')
        }
        const { data, total } = res.data.data
        this.tableData = data
        this.totalPage = total
      }).catch(error => {
        // 真实项目先检查统一拦截器是否已提示，避免重复
        this.$Message.error(error.message || '查询失败')
      }).finally(() => {
        this.isSearchLoading = false
        this.isTableLoading = false
      })
    },
    handleAdd () {
      this.formModalDataType = 'ADD'
      this.modalTitle = '新增'
      this.formModalData = this.initFormModalData()
      this.modalVisible = true
    },
    handleUpdate (row) {
      this.formModalDataType = 'UPDATE'
      this.modalTitle = '修改'
      this.formModalData = deepCopy(row)
      this.modalVisible = true
    },
    handleSubmit (name) {
      if (this.isSubmitLoading) return
      this.$refs[name].validate(valid => {
        if (!valid) return
        this.isSubmitLoading = true
        const urlPath = this.formModalDataType === 'ADD' ? 'add' : 'update'
        operateExampleRecordData(deepCopy(this.formModalData), urlPath).then(res => {
          if (res.status !== 200 || res.data.code !== '200' || !res.data.data.success) {
            throw new Error(res.data.msg || '保存失败')
          }
          this.$Message.success('保存成功')
          this.handleCancel()
          return this.getTableListData()
        }).catch(error => {
          this.$Message.error(error.message || '保存失败')
        }).finally(() => {
          this.isSubmitLoading = false
        })
      })
    },
    handleCancel () {
      this.modalVisible = false
      if (this.$refs.formModalData) this.$refs.formModalData.resetFields()
      this.formModalData = this.initFormModalData()
    }
  }
}
```

template按目标组件库接searchForm、formModalData等ref；搜索按钮handleSearch，翻页handleCurrentPageChange，编辑按钮handleUpdate(row)，Form绑定model/rules，Modal取消handleCancel，提交handleSubmit('formModalData')。表格封装/权限/布局/排序仅在目标具备相应契约时接入，不伪造组件或服务。

这里加入catch/finally是确保失败可恢复的质量修正，不声称它是源项目高频写法。独立新页可用清楚的handleCancel，不复刻历史handleCancle拼写。完整页面的样式沿用同域Less与已有工具类。
