# 🚀 ReqForge-CLI

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Cross--Platform-lightgrey.svg)]()
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)]()

**🌐 [简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)**

</div>

---

## 简体中文

### 🎉 项目介绍

**ReqForge-CLI** 是一款轻量级终端HTTP请求智能测试与Mock引擎，专为开发者打造的一站式API开发测试工具。

在日常开发中，我们经常需要：
- 🔍 快速测试API接口是否正常工作
- 🎭 生成Mock数据用于前端开发
- ⚡ 对API进行压力测试评估性能
- 🛡️ 检查API响应的安全性配置
- 📊 分析响应数据结构

ReqForge-CLI 将这些功能整合到一个零依赖、纯Python的终端工具中，让你无需安装Postman、Insomnia等重型GUI工具，即可在终端中完成所有API测试工作。

**灵感来源**：受 curl、httpie 等经典工具的启发，结合现代API开发需求，加入了智能Mock生成、响应分析、压力测试等创新功能。

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🚀 **零依赖** | 纯Python标准库实现，无需安装任何第三方包 |
| 🌐 **全HTTP方法** | 支持 GET/POST/PUT/DELETE/PATCH/HEAD/OPTIONS |
| 🎭 **智能Mock** | 基于JSON Schema自动生成逼真的测试数据 |
| 📊 **响应分析** | 自动分析性能、数据结构、安全头配置 |
| ⚡ **压力测试** | 内置并发压力测试，支持自定义并发数和请求量 |
| 📁 **集合管理** | 保存和批量执行API请求集合 |
| 🎨 **彩色输出** | 终端友好的彩色格式化输出 |
| 🔒 **SSL控制** | 支持禁用SSL验证（开发测试用） |
| 🌍 **跨平台** | 支持 Windows/macOS/Linux |

### 🚀 快速开始

#### 环境要求

- **Python**: 3.8 或更高版本
- **操作系统**: Windows / macOS / Linux

#### 安装

```bash
# 方式1: 直接下载使用
wget https://raw.githubusercontent.com/gitstq/ReqForge-CLI/main/reqforge.py
python3 reqforge.py --help

# 方式2: 通过pip安装
git clone https://github.com/gitstq/ReqForge-CLI.git
cd ReqForge-CLI
pip install -e .

# 方式3: 直接运行
python3 reqforge.py --help
```

#### 快速示例

```bash
# GET 请求
reqforge get https://api.github.com/users/octocat

# POST 请求 + 响应分析
reqforge post https://httpbin.org/post -d '{"name":"test"}' -a

# 生成Mock数据
reqforge mock

# 自定义Schema生成Mock
reqforge mock -s '{"type":"object","properties":{"id":{"type":"integer"},"email":{"type":"string","format":"email"}}}'

# 压力测试
reqforge load https://api.example.com/data -c 20 -n 200
```

### 📖 详细使用指南

#### 发送HTTP请求

```bash
# 基础GET请求
reqforge get https://api.example.com/users

# 带查询参数
reqforge get https://api.example.com/search -p q=python -p limit=10

# POST JSON数据
reqforge post https://api.example.com/users -d '{"name":"张三","age":25}'

# 从文件读取请求体
reqforge post https://api.example.com/upload -d @data.json

# 自定义请求头
reqforge get https://api.example.com/protected -H "Authorization: Bearer token123" -H "X-API-Version: 2"

# 禁用SSL验证（开发环境）
reqforge get https://localhost:8443/api --no-ssl

# 响应分析模式
reqforge get https://api.example.com/data -a
```

#### 生成Mock数据

```bash
# 使用默认Schema生成
reqforge mock

# 指定JSON Schema
reqforge mock -s '{
  "type": "object",
  "properties": {
    "user_id": {"type": "integer", "minimum": 1, "maximum": 9999},
    "username": {"type": "string"},
    "email": {"type": "string", "format": "email"},
    "created_at": {"type": "string", "format": "date-time"},
    "is_active": {"type": "boolean"}
  }
}'

# 从示例推断Schema
reqforge mock -e example.json

# 生成多条数据
reqforge mock -c 5
```

#### 压力测试

```bash
# 基础压力测试 (10并发, 100请求)
reqforge load https://api.example.com/data

# 自定义参数
reqforge load https://api.example.com/data \
  -X POST \
  -c 50 \
  -n 1000 \
  -d '{"test":true}' \
  -H "Content-Type: application/json"
```

#### 请求集合

```bash
# 保存集合
reqforge collection save my-api --from-history

# 列出所有集合
reqforge collection list

# 运行集合
reqforge collection run my-api
```

### 💡 设计思路与迭代规划

#### 技术选型原因

- **纯Python标准库**：零依赖意味着零安装成本，任何有Python的环境都能直接运行
- **urllib而非requests**：虽然requests更友好，但为了零依赖目标，选择urllib.request
- **argparse**：标准库内置，功能足够满足CLI需求

#### 后续迭代计划

- [ ] 支持环境变量和.env文件配置
- [ ] 添加请求历史记录和重放功能
- [ ] 支持WebSocket测试
- [ ] 导出测试结果到HTML/PDF报告
- [ ] 插件系统支持自定义扩展
- [ ] 响应数据对比(diff)功能

### 📦 打包与部署

```bash
# 构建分发包
make build

# 运行测试
make test

# 代码检查
make lint

# 清理构建产物
make clean
```

### 🤝 贡献指南

欢迎提交Issue和PR！请遵循以下规范：

- 提交前运行 `make test` 确保测试通过
- 使用 [Angular Commit规范](https://github.com/angular/angular/blob/main/CONTRIBUTING.md#commit)
- 新功能请附带测试用例

### 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

## 繁體中文

### 🎉 專案介紹

**ReqForge-CLI** 是一款輕量級終端HTTP請求智慧測試與Mock引擎，專為開發者打造的一站式API開發測試工具。

在日常開發中，我們經常需要：
- 🔍 快速測試API介面是否正常工作
- 🎭 生成Mock資料用於前端開發
- ⚡ 對API進行壓力測試評估效能
- 🛡️ 檢查API回應的安全性配置
- 📊 分析回應資料結構

ReqForge-CLI 將這些功能整合到一個零依賴、純Python的終端工具中，讓你無需安裝Postman、Insomnia等重型GUI工具，即可在終端中完成所有API測試工作。

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🚀 **零依賴** | 純Python標準庫實現，無需安裝任何第三方套件 |
| 🌐 **全HTTP方法** | 支援 GET/POST/PUT/DELETE/PATCH/HEAD/OPTIONS |
| 🎭 **智慧Mock** | 基於JSON Schema自動生成逼真的測試資料 |
| 📊 **回應分析** | 自動分析效能、資料結構、安全頭配置 |
| ⚡ **壓力測試** | 內建並發壓力測試，支援自定義並發數和請求量 |
| 📁 **集合管理** | 儲存和批次執行API請求集合 |
| 🎨 **彩色輸出** | 終端友好的彩色格式化輸出 |
| 🔒 **SSL控制** | 支援禁用SSL驗證（開發測試用） |
| 🌍 **跨平台** | 支援 Windows/macOS/Linux |

### 🚀 快速開始

#### 環境要求

- **Python**: 3.8 或更高版本
- **作業系統**: Windows / macOS / Linux

#### 安裝

```bash
# 方式1: 直接下載使用
wget https://raw.githubusercontent.com/gitstq/ReqForge-CLI/main/reqforge.py
python3 reqforge.py --help

# 方式2: 透過pip安裝
git clone https://github.com/gitstq/ReqForge-CLI.git
cd ReqForge-CLI
pip install -e .
```

#### 快速範例

```bash
# GET 請求
reqforge get https://api.github.com/users/octocat

# POST 請求 + 回應分析
reqforge post https://httpbin.org/post -d '{"name":"test"}' -a

# 生成Mock資料
reqforge mock

# 壓力測試
reqforge load https://api.example.com/data -c 20 -n 200
```

### 📖 詳細使用指南

#### 發送HTTP請求

```bash
# 基礎GET請求
reqforge get https://api.example.com/users

# 帶查詢參數
reqforge get https://api.example.com/search -p q=python -p limit=10

# POST JSON資料
reqforge post https://api.example.com/users -d '{"name":"張三","age":25}'

# 自定義請求頭
reqforge get https://api.example.com/protected -H "Authorization: Bearer token123"

# 回應分析模式
reqforge get https://api.example.com/data -a
```

#### 生成Mock資料

```bash
# 使用預設Schema生成
reqforge mock

# 指定JSON Schema
reqforge mock -s '{
  "type": "object",
  "properties": {
    "user_id": {"type": "integer"},
    "email": {"type": "string", "format": "email"}
  }
}'

# 生成多條資料
reqforge mock -c 5
```

#### 壓力測試

```bash
# 基礎壓力測試
reqforge load https://api.example.com/data

# 自定義參數
reqforge load https://api.example.com/data -X POST -c 50 -n 1000
```

### 📄 開源協議

本專案採用 [MIT License](LICENSE) 開源協議。

---

## English

### 🎉 Introduction

**ReqForge-CLI** is a lightweight terminal HTTP request intelligent testing & mock engine — an all-in-one API development testing tool built for developers.

In daily development, we often need to:
- 🔍 Quickly test if API endpoints are working
- 🎭 Generate mock data for frontend development
- ⚡ Perform load testing to evaluate API performance
- 🛡️ Check API response security configurations
- 📊 Analyze response data structures

ReqForge-CLI integrates all these features into a zero-dependency, pure Python terminal tool, allowing you to complete all API testing work in the terminal without installing heavy GUI tools like Postman or Insomnia.

**Inspiration**: Inspired by classic tools like curl and httpie, combined with modern API development needs, adding innovative features like intelligent mock generation, response analysis, and load testing.

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🚀 **Zero Dependencies** | Pure Python standard library, no third-party packages needed |
| 🌐 **Full HTTP Methods** | Support GET/POST/PUT/DELETE/PATCH/HEAD/OPTIONS |
| 🎭 **Smart Mock** | Generate realistic test data based on JSON Schema |
| 📊 **Response Analysis** | Auto-analyze performance, data structure, security headers |
| ⚡ **Load Testing** | Built-in concurrent load testing with customizable parameters |
| 📁 **Collection Manager** | Save and batch execute API request collections |
| 🎨 **Colorful Output** | Terminal-friendly colorful formatted output |
| 🔒 **SSL Control** | Support disabling SSL verification (for dev/testing) |
| 🌍 **Cross-Platform** | Support Windows/macOS/Linux |

### 🚀 Quick Start

#### Requirements

- **Python**: 3.8 or higher
- **OS**: Windows / macOS / Linux

#### Installation

```bash
# Method 1: Direct download
wget https://raw.githubusercontent.com/gitstq/ReqForge-CLI/main/reqforge.py
python3 reqforge.py --help

# Method 2: Install via pip
git clone https://github.com/gitstq/ReqForge-CLI.git
cd ReqForge-CLI
pip install -e .
```

#### Quick Examples

```bash
# GET request
reqforge get https://api.github.com/users/octocat

# POST request + analysis
reqforge post https://httpbin.org/post -d '{"name":"test"}' -a

# Generate mock data
reqforge mock

# Load testing
reqforge load https://api.example.com/data -c 20 -n 200
```

### 📖 Detailed Usage

#### Send HTTP Requests

```bash
# Basic GET request
reqforge get https://api.example.com/users

# With query parameters
reqforge get https://api.example.com/search -p q=python -p limit=10

# POST JSON data
reqforge post https://api.example.com/users -d '{"name":"John","age":25}'

# Custom headers
reqforge get https://api.example.com/protected -H "Authorization: Bearer token123"

# Response analysis mode
reqforge get https://api.example.com/data -a
```

#### Generate Mock Data

```bash
# Use default schema
reqforge mock

# Specify JSON Schema
reqforge mock -s '{
  "type": "object",
  "properties": {
    "user_id": {"type": "integer"},
    "email": {"type": "string", "format": "email"}
  }
}'

# Generate multiple items
reqforge mock -c 5
```

#### Load Testing

```bash
# Basic load test
reqforge load https://api.example.com/data

# Custom parameters
reqforge load https://api.example.com/data -X POST -c 50 -n 1000
```

### 💡 Design & Roadmap

#### Why Pure Standard Library?

- **Zero Dependencies**: Zero installation cost, works in any Python environment
- **urllib over requests**: To achieve the zero-dependency goal
- **argparse**: Built-in standard library, sufficient for CLI needs

#### Roadmap

- [ ] Environment variables and .env file support
- [ ] Request history and replay functionality
- [ ] WebSocket testing support
- [ ] Export test results to HTML/PDF reports
- [ ] Plugin system for custom extensions
- [ ] Response data diff comparison

### 🤝 Contributing

Welcome to submit Issues and PRs! Please follow these guidelines:

- Run `make test` before submitting
- Follow [Angular Commit Convention](https://github.com/angular/angular/blob/main/CONTRIBUTING.md#commit)
- Include test cases for new features

### 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

**Made with ❤️ by ReqForge Team**

⭐ Star us on GitHub — it motivates us a lot!

</div>
