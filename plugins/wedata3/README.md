# Wedata3.0 官方插件

Data+AI一体化平台，内置Wedata各种能力调用的Skills，通过DataAgents相关Skills可以快速开发调用Wedata引擎、数据、AI资源的数据智能体，并可自动部署到云端直接使用。

## Skills

| Skill | 说明 |
|-------|------|
| **wedata-quickstart** | 本地环境配置与启动引导 |
| **wedata-deploy** | 代码上传与远程部署 |
| **discover-tools** | 发现工作空间中可用的 MCP 服务器和工具 |
| **add-tools** | 将 MCP 工具添加到 Agent 配置 |
| **modify-agent** | 修改 Agent 代码、模型、指令或 MCP 工具 |
| **wedata-local-mcp-example** | 生成本地 function_tool 封装远端 MCP 调用 |

## 目录结构

```
wedata3/
├── .codebuddy-plugin/
│   └── plugin.json
├── skills/
│   ├── wedata-quickstart/
│   │   └── SKILL.md
│   ├── wedata-deploy/
│   │   └── SKILL.md
│   ├── discover-tools/
│   │   ├── SKILL.md
│   │   └── scripts/
│   │       └── discover_mcp_servers.py
│   ├── add-tools/
│   │   └── SKILL.md
│   ├── modify-agent/
│   │   └── SKILL.md
│   └── wedata-local-mcp-example/
│       ├── SKILL.md
│       └── resources/
│           ├── local_sql_query_tool.py.template
│           └── local_table_tool.py.template
└── README.md
```
