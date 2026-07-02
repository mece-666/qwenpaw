# M5 测试报告交付物

**项目名称**: QwenPaw 多智能体应用平台  
**测试模块**: presales_demo_helper Skill  
**交付日期**: 2026-07-02  

---

## 📦 交付清单

本次交付包含以下文件：

### 1. 核心文档

| 文件名 | 类型 | 说明 | 用途 |
|--------|------|------|------|
| `M5_测试报告_售前演示助手.md` | Markdown | 完整测试报告模板 | 填写测试结果后上传到钉钉文档 |
| `M5_测试截图指南.md` | Markdown | 截图获取指南 | 指导如何生成 8 张关键截图 |
| `generate_test_report.py` | Python | 自动化测试脚本 | 自动运行测试并生成报告 |

### 2. Spec 文档

| 文件名 | 类型 | 说明 | 用途 |
|--------|------|------|------|
| `.qoder/specs/presales_demo_helper_spec.md` | Markdown | 完整 Spec 文档 | 开发、测试、验收的依据 |
| `.qoder/rules/presales_demo_helper.md` | Markdown | Rule 规则文件 | Qoder 代码生成的约束规范 |

### 3. 辅助文件

| 文件名 | 类型 | 说明 | 用途 |
|--------|------|------|------|
| `M5_交付物总览.md` | Markdown | 本文档 | 快速了解所有交付物 |

---

##  快速开始

### 方式 1: 使用自动化脚本（推荐）

```bash
cd d:\CURSOR\QwenPaw-main\QwenPaw-main

# 运行自动化测试并生成报告
python generate_test_report.py

# 查看生成的报告
open test_results/test_summary.txt       # 文本摘要
open test_results/test_report.html       # HTML 报告（浏览器打开）
open test_results/test_report.json       # JSON 原始数据
```

**输出示例**：
```
🚀 开始执行 M5 测试套件...

============================================================
运行 unit 测试: tests/unit/agents/tools/test_format_memo.py
============================================================
tests/unit/agents/tools/test_format_memo.py::test_format_memo_standard PASSED
tests/unit/agents/tools/test_format_memo.py::test_format_memo_missing_section1 PASSED
...

✅ 文本摘要已保存: test_results/test_summary.txt
✅ HTML 报告已保存: test_results/test_report.html
✅ JSON 数据已保存: test_results/test_report.json

============================================================
M5 测试报告 - 售前演示助手 Skill
============================================================
测试日期: 2026-07-02 14:30:00
...
总测试数: 24
通过: 24
失败: 0
跳过: 0
通过率: 100.0%
============================================================
```

### 方式 2: 手动执行测试

```bash
cd d:\CURSOR\QwenPaw-main\QwenPaw-main

# 运行单元测试
pytest tests/unit/agents/tools/test_format_memo.py -v
pytest tests/unit/agents/mcp/test_mcp_client.py -v
pytest tests/unit/agents/memory/test_presales_namespace.py -v

# 运行集成测试
pytest tests/integration/test_skills_presales.py -v
pytest tests/integration/test_channel_dingtalk_trigger.py -v

# 运行 E2E 测试
pytest tests/e2e/test_presales_e2e.py -v
pytest tests/e2e/test_fallback_modes.py -v
```

### 方式 3: 直接填写测试报告

1. 打开 `M5_测试报告_售前演示助手.md`
2. 根据实际测试结果，修改以下内容：
   - 测试人员姓名
   - 测试日期
   - 各章节的测试结果表格
   - 已知问题与风险
3. 按照 `M5_测试截图指南.md` 获取 8 张截图
4. 将报告和截图上传到钉钉文档系统

---

## 📸 截图获取流程

### 步骤 1: 准备测试环境

```bash
# 确保 Agent 后端服务正在运行
cd d:\CURSOR\QwenPaw-main\QwenPaw-main
python -m qwenpaw.app.server --port 8000

# 确保 MCP Server 正在运行（如果是本地 Mock）
python mcp_server.py --port 8080
```

### 步骤 2: 按顺序获取截图

参考 `M5_测试截图指南.md` 中的详细说明，依次获取：

1. ✅ **Skill 目录结构** - VS Code 文件树或 PowerShell tree 命令
2. ✅ **钉钉群 @ 触发效果** - 钉钉客户端对话界面
3. ✅ **4 段式备忘录输出** - 机器人回复特写
4. ✅ **MCP 配置验证** - agent.json 配置文件
5. ✅ **Memory 命名空间隔离** - 调试接口或日志
6. ✅ **格式校验工具运行效果** - Pytest 输出或日志
7. ✅ **降级模式测试** - MCP 故障时的降级响应
8. ✅ **Pytest 测试报告** - 完整测试执行结果

### 步骤 3: 整理截图文件

将截图按以下命名保存：
```
screenshot_01_skill_structure.png
screenshot_02_dingtalk_trigger.png
screenshot_03_memo_output.png
screenshot_04_mcp_config.png
screenshot_05_memory_namespace.png
screenshot_06_format_validation.png
screenshot_07_fallback_mode.png
screenshot_08_pytest_report.png
```

### 步骤 4: 上传到钉钉文档

1. 访问钉钉文档系统
2. 找到 "M5-测试报告" 页面
3. 点击 "粘贴、拖拽文件到这里或浏览本地文件"
4. 选择上述 8 张截图文件
5. 添加说明文字并提交

---

## 📋 验收标准

### Gate 1: 所有 Requirement 有对应 Task

检查 `.qoder/specs/presales_demo_helper_spec.md` 中：
- [ ] R1-R14 每个 Requirement 都有对应的 Task 编号
- [ ] 无遗漏的 Requirement

### Gate 2: 所有 Decision 覆盖陷阱

检查 Design 段落中：
- [ ] D1-D6 覆盖了 C1-C7 全部 7 个陷阱
- [ ] 每个 Decision 都有明确的理由和替代方案

### Gate 3: 所有 Task 可独立验收

检查 Tasks 段落中：
- [ ] 每个 Task 都有明确的验收标准（WHEN/THEN）
- [ ] Task 之间无循环依赖

### Gate 4: 回归测试通过

运行自动化测试脚本：
```bash
python generate_test_report.py
```

确认：
- [ ] 所有 24 个测试用例通过
- [ ] 通过率 ≥ 95%
- [ ] 无阻塞性 BUG

---

## ❓ 常见问题

### Q1: 自动化测试脚本报错？

**可能原因**：
1. 未安装 pytest-json-report 插件
2. 测试文件路径不正确
3. Python 版本不兼容

**解决方案**：
```bash
# 安装依赖
pip install pytest pytest-json-report

# 检查 Python 版本
python --version  # 需要 ≥ 3.11

# 手动运行单个测试排查
pytest tests/unit/agents/tools/test_format_memo.py -v
```

### Q2: 截图模糊或不清晰？

**解决方案**：
1. 使用高分辨率显示器（≥ 1920x1080）
2. 截图时使用 PNG 格式（无损压缩）
3. 避免缩放截图，保持原始分辨率

### Q3: 钉钉群没有机器人回复？

**排查步骤**：
1. 检查 Agent 后端服务是否运行：
   ```bash
   curl http://localhost:8000/api/health
   ```
2. 检查钉钉 Webhook 配置是否正确
3. 查看 `logs/agent.log` 是否有错误信息

### Q4: MCP 服务连接失败？

**排查步骤**：
1. 检查 MCP Server 是否运行：
   ```bash
   curl http://localhost:8080/health
   ```
2. 检查 `config/agent.json` 中的 MCP 配置
3. 验证 API Key 是否正确（环境变量 `CUSTOMER_API_KEY`）

### Q5: Memory 命名空间隔离不生效？

**排查步骤**：
1. 检查 `presales_cache` namespace 是否正确创建
2. 验证 TTL 设置是否为 300 秒
3. 查看日志中是否有跨 namespace 访问的错误

---

## 📞 技术支持

如遇问题，请联系：

- **项目负责人**: [填写姓名]
- **测试负责人**: [填写姓名]
- **邮箱**: [填写邮箱]
- **钉钉群**: [填写群号]

---

## 📅 后续计划

### v1.1 待修复问题

| 问题 ID | 描述 | 优先级 | 预计完成 |
|--------|------|-------|---------|
| BUG-01 | 模糊匹配不支持英文客户名 | P2 | 2026-07-10 |
| BUG-02 | Memory TTL 在高并发下可能提前失效 | P1 | 2026-07-08 |

### v1.2 功能增强

- [ ] 支持多语言客户名称匹配
- [ ] 增加缓存预热机制
- [ ] 优化 MCP 调用性能（批量查询）

---

##  参考文档

- [Spec 文档](./.qoder/specs/presales_demo_helper_spec.md)
- [Rule 文件](./.qoder/rules/presales_demo_helper.md)
- [测试报告模板](./M5_测试报告_售前演示助手.md)
- [截图指南](./M5_测试截图指南.md)
- [项目 README](./README.md)

---

**交付状态**: ✅ 已完成  
**审核状态**: ⏳ 待审核  
**批准状态**: ⏳ 待批准
