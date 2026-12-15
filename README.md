# 基于Flask+Vue的癌症数据分析与可视化系统

**项目编号** `A-020`  
**技术栈** Flask / Vue

需要源码、SQL 或配套资料，请通过[领取说明](https://github.com/shiyecoder/project-showcase/blob/main/GET-PROJECT.md)里的微信或抖音联系，发送「领取项目 A-020，基于Flask+Vue的癌症数据分析与可视化系统」。具体材料以回复为准。

## 项目简介

本系统基于公开的癌症诊疗数据集（SEER数据），通过大数据处理与可视化技术，整合癌症患者诊断、治疗、生存等多维度信息，为医学研究者、公共卫生管理者提供便捷的数据洞察工具。

为管理员提供分析、认证、角色、患者、公告、用户等后台管理能力，保证基础数据可维护、业务记录可追溯。

**功能范围覆盖**　数据集导入、数据校验、多维条件筛选、发病率死亡率统计、生存率对比、图表联动钻取。

#### 适用角色

- **管理员（admin）**　系统所有权限。
- **医学研究员（researcher）**　数据查询、分析、可视化、个人信息。
- **普通用户（user）**　基础数据查看、可视化、个人信息。

#### 核心功能

**个人中心模块**

2 修改个人信息（昵称、邮箱、手机、性别）。3 上传/更换头像（图片上传组件，更新后右上角实时刷新）。

**系统管理模块**

- **用户列表（分页、搜索**　用户名/昵称/状态）。
- 新增用户、编辑、删除、重置密码、启用/禁用。
- 为角色分配菜单权限（树形选择）。
- 3 菜单管理（隐藏在前端导航中，但接口保留）。
- 菜单按权限动态加载到侧边栏。

- **多条件搜索**　患者ID、性别、年龄段、原发部位、诊断年份、生存状态。

**数据可视化与统计分析（仪表盘/首页）**

- 各癌症原发部位 TOP10（柱状图）。
- **附加统计卡片**　总病例数、存活数、死亡数、覆盖年份数。

**深度分析模块（独立页面）**

1 生存分析（生存月数分布、Kaplan-Meier 曲线近似）。2 治疗方式分析（手术/放疗/化疗交叉统计）。3 分期分布分析（AJCC 分期堆叠柱状图）。4 转移情况分析（骨/脑/肝/肺转移占比）。5 自定义查询分析（按癌症类型、年份范围筛选）。

**公告管理模块**

1 公告列表（分页、按标题搜索）。2 新增/编辑/删除公告（管理员）。

1 全局时间格式化函数（前后端统一）。

200 成功，401 未认证，403 无权限，500 服务器错误。

- **界面采用经典后台三栏结构**　顶部栏（系统名称 + 当前用户 + 退出） + 左侧菜单（按模块折叠） + 右侧内容区（路由视图）。菜单项与路由表一一对应，登录后按角色加载。

该模块的接口由框架路由直接映射到处理函数，核心逻辑集中在服务端对数据表的读写与参数校验上。请求参数与返回结构遵循第 2 章 3.4 节的统一约定。

- **越权防护**　查询与修改操作均带当前登录用户 ID 作为条件，防止通过改 URL 参数访问他人数据。

**性能优化**

- **分页查询**　列表接口统一使用分页参数（pageNum / pageSize），数据库层 LIMIT，避免全表返回。
- **静态资源**　图片统一存放于 uploads / static 目录，由服务端直接返回，避免重复读写数据库。
- **连接池**　数据库连接由框架连接池统一管理（SQLAlchemy Pool），避免每次请求新建连接。

#### 系统设计

**数据库表设计（核心）**

sys_user_role 用户角色关联表。sys_role_menu 角色菜单关联表。cancer_patient 癌症患者数据表（核心数据）。sys_login_log 登录日志表（可选）。

请求自上而下穿过各层，返回值再自下而上封装。登录态校验通过装饰器注入到每个接口函数上。

## 界面截图

[![演示视频 00:12](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/01.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/01.jpg)
[![演示视频 01:11](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/02.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/02.jpg)

[![演示视频 01:46](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/03.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/03.jpg)
[![项目界面 4](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/04.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/04.jpg)

[![项目界面 5](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/05.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/05.jpg)
[![项目界面 6](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/06.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/06.jpg)

[![项目界面 7](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/07.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/07.jpg)
[![项目界面 8](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/08.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/08.jpg)

[![项目界面 9](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/09.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/09.jpg)
[![项目界面 10](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/10.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-020/10.jpg)

图片来自项目原始截图、演示视频截帧。

### 演示视频

原项目包含演示视频。联系时发送「领取项目 A-020」，可一并询问对应视频。

[返回项目总目录](https://github.com/shiyecoder/project-showcase)
